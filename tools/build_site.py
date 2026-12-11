#!/usr/bin/env python3
"""
build_site.py - membangun halaman statis HTML dari website referensi PROJECT-TRIP.

Cara pakai (hanya perlu dijalankan ulang bila konten referensi berubah):
  1. Jalankan website referensi (php artisan serve -> http://127.0.0.1:8000).
  2. python tools/build_site.py

Hasilnya HTML5 statis (tanpa framework). Interaksi ada di js/main.js,
gaya di css/*.css. Halaman admin dan akun/dashboard sengaja tidak dibuat.
"""
import json, os, re, sys, urllib.request, urllib.parse
from bs4 import BeautifulSoup

SRC = os.environ.get('REF_URL', 'http://127.0.0.1:8000')
OUT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
DATA = json.load(open(os.path.join(OUT, 'tools', 'data.json'), encoding='utf8'))

# CSS/JS dibundel oleh tools/bundle.py (site.<hash>.css / site.<hash>.js); HTML cukup menunjuk site.css / site.js,
# lalu pasca-proses (tools/optimize_html.py + fa_subset.py + bundle.py) menyisipkan nama berhash.

LEGACY = {old: d['slug'] for d in DATA['destinations'] for old in json.loads(d['legacy_slugs'] or '[]')}

STATIC = {
    '': 'index.html', 'tours/open-trip/all': 'open-trip.html', 'open-trip': 'open-trip.html',
    'destinasi': 'destinasi.html', 'wisata-indonesia': 'wisata-indonesia.html', 'private-trip': 'private-trip.html',
    'tentang-kami': 'tentang-kami.html', 'kontak-kami': 'kontak-kami.html', 'artikel': 'artikel.html',
    'kebijakan-privasi': 'kebijakan-privasi.html', 'syarat-ketentuan': 'syarat-ketentuan.html',
    'kebijakan-pengembalian-dana': 'kebijakan-pengembalian-dana.html',
}


def map_path(path):
    """Path situs referensi -> nama berkas statis relatif."""
    p = path.strip('/')
    if p in STATIC: return STATIC[p]
    m = re.match(r'tours/open-trip/([^/]+)$', p)
    if m: return f'trip-{m.group(1)}.html'
    m = re.match(r'booking/([^/]+)$', p)
    if m: return f'booking-{m.group(1)}.html'
    m = re.match(r'destinasi/([^/]+)$', p)
    if m: return f'destinasi-{LEGACY.get(m.group(1), m.group(1))}.html'
    m = re.match(r'artikel/([^/]+)$', p)
    if m: return f'artikel-{m.group(1)}.html'
    m = re.match(r'checkout/([^/]+)$', p)
    if m: return f'checkout.html?code={m.group(1)}'
    m = re.match(r'invoice/([^/]+)$', p)
    if m: return f'invoice.html?code={m.group(1)}'
    m = re.match(r'build/assets/(.*\.(?:woff2|woff))$', p)
    if m: return 'assets/fonts/' + re.sub(r'-[A-Za-z0-9_]{8}(\.woff2?)$', lambda x: x.group(1), m.group(1))
    if p.startswith('images/'): return 'assets/' + p
    if p == 'favicon.ico': return 'assets/images/logo/logo-unpam-xs.webp'
    return None


_HOST = re.escape(SRC.split('://', 1)[1])
URL_RE = re.compile(r'http:(\\?/\\?/)' + _HOST + r'((?:\\?/)[^"\'\s<>)]*)?')


ROOT_RE = re.compile(r'(href=")(/[^"/#][^"]*)(")')


def rewrite_root(html):
    """Tautan root-relatif (mis. di isi artikel) -> berkas statis."""
    def sub(m):
        path, _, rest = m.group(2).partition('?')
        mp = map_path(path)
        if mp is None: return m.group(0)
        return m.group(1) + mp + (('&' if '?' in mp else '?') + rest if rest else '') + m.group(3)
    return ROOT_RE.sub(sub, html)


def rewrite_urls(html):
    def sub(m):
        esc = '\\' in (m.group(1) or '')
        raw = (m.group(2) or '/').replace('\\/', '/')
        raw = raw.replace('&amp;', '&')
        path, _, rest = raw.partition('?')
        frag = ''
        if '#' in (rest or path):
            if rest: rest, _, frag = rest.partition('#')
            else: path, _, frag = path.partition('#')
        mapped = map_path(path)
        if mapped is None:
            out = '#'
        else:
            out = mapped
            if rest:
                out += ('&' if '?' in out else '?') + rest
            if frag: out += '#' + frag
        out = out.replace('&', '&amp;') if not esc else out
        return out.replace('/', '\\/') if esc else out
    return URL_RE.sub(sub, html)


def fetch(path):
    req = urllib.request.Request(SRC + path, headers={'Accept-Language': 'id'})
    try:
        with urllib.request.urlopen(req) as r:
            return r.read().decode('utf8', 'replace')
    except urllib.error.HTTPError as e:
        return e.read().decode('utf8', 'replace')


def is_account_link(a):
    h = a.get('href', '')
    return bool(re.search(r'/(masuk|daftar|akun|keluar|admin)(/|$|\?)', h)) or h.endswith('/masuk') or h.endswith('/akun')


def transform(html, name, depth_assets=True):
    html = re.sub(r'<script id="browser-logger-active">.*?</script>', '', html, flags=re.S)
    html = re.sub(r'<script>\s*window\.UT_T = .*?</script>', '', html, flags=re.S)
    raw_hero = BeautifulSoup(html, 'html.parser').select_one('[data-hero][data-slides]')
    raw_slides = json.loads(raw_hero['data-slides']) if raw_hero else None
    html = rewrite_root(rewrite_urls(html))
    soup = BeautifulSoup(html, 'html.parser')
    hero = soup.select_one('[data-hero][data-slides]')
    if hero is not None and raw_slides:
        # JSON slide di-bangun ulang agar URL tujuan benar (tanpa menyentuh teks lain)
        for sl in raw_slides:
            sl['url'] = map_path(urllib.parse.urlparse(sl['url']).path) or '#'
        hero['data-slides'] = json.dumps(raw_slides, ensure_ascii=False)
    head = soup.head
    for t in head.find_all(['link', 'script']):
        s = (t.get('href') or t.get('src') or '')
        if 'assets/app-' in s or 'app-' in s and s.endswith(('.css', '.js')) or t.get('rel') == ['modulepreload']:
            t.decompose()
    for t in head.find_all('meta', attrs={'name': 'csrf-token'}): t.decompose()
    for t in soup.find_all('script', attrs={'type': 'module'}): t.decompose()
    for t in soup.find_all('link', attrs={'rel': 'stylesheet'}): t.decompose()
    head.append(soup.new_tag('link', rel='stylesheet', href='assets/css/site.css'))
    sc = soup.new_tag('script', src='assets/js/site.js'); sc['defer'] = ''
    soup.body.append(sc)
    # favicon
    for l in head.find_all('link', attrs={'rel': 'icon'}): l['href'] = 'assets/images/logo/logo-unpam-xs.webp'
    # input CSRF
    for i in soup.find_all('input', attrs={'name': '_token'}): i.decompose()
    for i in soup.find_all('input', attrs={'name': '_method'}): i.decompose()
    # tautan akun/dashboard: dibuang (hanya website publik)
    for a in list(soup.find_all('a')):
        if a.attrs is None or a.decomposed: continue
        if is_account_link(a) or a.get('href') == '#' and a.get_text(strip=True) in ('Masuk', 'Daftar', 'Dashboard Akun'):
            par = a.parent
            if par.name == 'li': par.decompose()
            elif par.name == 'p' and re.search(r'akun|account', par.get_text(), re.I): par.decompose()
            else: a.decompose()
    # bahasa
    for a in soup.select('a.lang-opt'):
        lang = a.get('lang', 'id')
        a['href'] = '#'
        a['data-lang'] = lang
        a['role'] = 'button'
    # Penanda halaman aktif untuk footer ("Minta Penawaran" tetap)
    out = str(soup)
    out = out.replace('<script src="js/main.js" defer=""></script>', '<script src="js/main.js" defer></script>')
    return soup, out


def save(name, content):
    path = os.path.join(OUT, name)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf8', newline='\n') as f:
        f.write(content)


def build_listing():
    """Kumpulkan SEMUA kartu trip (semua halaman) agar filter/urut/paginasi berjalan di sisi klien."""
    first = fetch('/tours/open-trip/all/')
    pages = re.findall(r'\?page=(\d+)', first)
    n = max(map(int, pages)) if pages else 1
    cards = []
    for p in range(1, n + 1):
        h = first if p == 1 else fetch(f'/tours/open-trip/all/?page={p}')
        s = BeautifulSoup(h, 'html.parser')
        cards += s.select('a.trip-row')
    trips = {t['slug']: t for t in DATA['trips']}
    html = rewrite_urls(first)
    soup, _ = transform(first, 'open-trip.html')
    grid = None
    for g in soup.select('div.d-grid.gap-3'):
        if g.select_one('a.trip-row'): grid = g; break
    grid.clear()
    for c in cards:
        c = BeautifulSoup(rewrite_urls(str(c)), 'html.parser').a
        slug = re.search(r'trip-(.+)\.html', c['href']).group(1)
        t = trips[slug]
        price = int(float(t['price_promo'] or t['price_normal']))
        dates = sorted(s['departure_date'] for s in t['schedules'])
        c['data-trip'] = ''
        c['data-slug'] = slug
        c['data-price'] = str(price)
        c['data-category'] = t['category']
        c['data-province'] = t['province']
        c['data-days'] = str(t['duration_days'])
        c['data-rating'] = str(t['rating'])
        c['data-reviews'] = str(t['review_count'])
        c['data-views'] = str(t['view_count'])
        c['data-created'] = t['created_at']
        c['data-id'] = str(t['id'])
        c['data-dates'] = ','.join(dates)
        c['data-search'] = ' '.join([t['name'], t['location'], t['province'], t['city'], t['short_description']]).lower()
        grid.append(c)
    # pager & hitungan diganti JS
    pager = soup.select_one('nav.trip-pager')
    if pager: pager.clear()
    return soup


N_PROV = len({d['province'] for d in DATA['destinations']})


def finish(soup, name, extra=None):
    out = str(soup)
    # teks statis di layout/halaman yang menyebut cakupan provinsi mengikuti data destinasi
    out = out.replace('38 provinsi', f'{N_PROV} provinsi')
    out = re.sub(r'<script defer="" src="(assets/js/[^"]+)"></script>', lambda m: '<script defer src="' + m.group(1) + '"></script>', out)
    # url() di custom property (--hero dll.) di-resolve relatif ke css/app.css, bukan ke dokumen
    out = re.sub(r"(--[\w-]+:\s*url\(['\"]?)assets/images/", lambda m: m.group(1) + '../images/', out)
    for a, b in (('data-bs-toggle', 'data-toggle'), ('data-bs-target', 'data-target'), ('data-bs-dismiss', 'data-dismiss'), ('data-bs-parent', 'data-parent')):
        out = out.replace(a, b)
    if not out.lstrip().lower().startswith('<!doctype'): out = '<!DOCTYPE html>\n' + out
    save(name, out)


def prune_broken_links(names):
    """Tautan 'Kuliner khas' (wisata-indonesia) ke destinasi yang tidak ada dibuang; kartu hidangan tetap tampil.
    Tautan internal rusak lain hanya dilaporkan."""
    have = set(names)
    for name in names:
        path = os.path.join(OUT, name)
        soup = BeautifulSoup(open(path, encoding='utf8').read(), 'html.parser')
        changed = False
        for a in soup.find_all('a', href=True):
            target = a['href'].split('#')[0].split('?')[0]
            if re.match(r'^(destinasi|trip|booking|artikel)-.+\.html$', target) and target not in have:
                if 'wi-more' in (a.get('class') or []):
                    a.decompose(); changed = True
                else:
                    print('PERINGATAN tautan rusak', name, '->', target)
        if changed:
            save(name, str(soup).replace('<script defer="" src=', '<script defer src='))


def main():
    names = []
    # halaman statis
    simple = [('/', 'index.html'), ('/destinasi/', 'destinasi.html'), ('/wisata-indonesia/', 'wisata-indonesia.html'),
              ('/private-trip/', 'private-trip.html'), ('/tentang-kami/', 'tentang-kami.html'), ('/kontak-kami/', 'kontak-kami.html'),
              ('/artikel/', 'artikel.html'), ('/kebijakan-privasi/', 'kebijakan-privasi.html'),
              ('/syarat-ketentuan/', 'syarat-ketentuan.html'), ('/kebijakan-pengembalian-dana/', 'kebijakan-pengembalian-dana.html')]
    for url, name in simple:
        soup, _ = transform(fetch(url), name)
        finish(soup, name); names.append(name)
    # listing
    finish(build_listing(), 'open-trip.html'); names.append('open-trip.html')
    # detail trip + booking
    for t in DATA['trips']:
        for pre, url in (('trip', f"/tours/open-trip/{t['slug']}/"), ('booking', f"/booking/{t['slug']}/")):
            soup, _ = transform(fetch(url), f"{pre}-{t['slug']}.html")
            finish(soup, f"{pre}-{t['slug']}.html"); names.append(f"{pre}-{t['slug']}.html")
    for d in DATA['destinations']:
        soup, _ = transform(fetch(f"/destinasi/{d['slug']}/"), f"destinasi-{d['slug']}.html")
        finish(soup, f"destinasi-{d['slug']}.html"); names.append(f"destinasi-{d['slug']}.html")
    # artikel: ambil slug dari halaman daftar
    arts = re.findall(r'href="' + re.escape(SRC) + r'/artikel/([^"/]+)', fetch('/artikel/'))
    for slug in dict.fromkeys(arts):
        soup, _ = transform(fetch(f'/artikel/{slug}/'), f'artikel-{slug}.html')
        finish(soup, f'artikel-{slug}.html'); names.append(f'artikel-{slug}.html')
    # shell checkout/invoice: kerangka (navbar, footer) dari halaman booking; isi dirender js/pages.js dari localStorage
    base = fetch(f"/booking/{DATA['trips'][0]['slug']}/")
    for name, title in (('checkout.html', 'Pembayaran - UNPAM TRIP'), ('invoice.html', 'Invoice - UNPAM TRIP')):
        soup, _ = transform(base, name)
        soup.title.string = title
        main = soup.find('main'); main.clear()
        for sc in soup.find_all('script'):
            if not sc.get('src') and 'bookingForm' in sc.get_text(): sc.decompose()
        for t in soup.select('meta[name=description],meta[property^="og:"]'): t.decompose()
        if name == 'invoice.html':
            soup.select_one('header[data-nav]')['class'] = ['ut-nav']
        finish(soup, name); names.append(name)
    # 404
    soup, _ = transform(fetch('/halaman-yang-tidak-ada'), '404.html')
    finish(soup, '404.html'); names.append('404.html')
    prune_broken_links(names)
    print(len(names), 'halaman dibangun')
    # pasca-proses performa: HTML -> aset bundel berhash (urutan penting: optimize_html -> fa_subset -> bundle)
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import optimize_html, fa_subset, bundle, search_index
    optimize_html.run(); fa_subset.main(); search_index.main(); bundle.main()


if __name__ == '__main__':
    main()
