"""QA otomatis (Playwright): jalankan server lokal (python tools/dev_server.py 5601) lalu:
   python tools/qa_playwright.py [http://127.0.0.1:5601]
Memeriksa: redirect 301 URL lama, semua halaman terbuka (desktop/tablet/mobile) tanpa error JS / aset gagal / gambar rusak,
tautan internal valid, serta fitur utama (autocomplete, filter, slider, bahasa, booking -> invoice)."""
import http.client, json, os, re, sys, urllib.parse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import routes
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else 'http://127.0.0.1:5601').rstrip('/')
HOST = urllib.parse.urlsplit(BASE)
RES = []


def ok(name, cond, info=''):
    RES.append((name, bool(cond)))
    print(('PASS ' if cond else 'FAIL ') + name + (' | ' + str(info) if (info and not cond) else ''))
    return cond


def head(path):
    c = http.client.HTTPConnection(HOST.hostname, HOST.port, timeout=10)
    c.request('GET', path); r = c.getresponse(); loc = r.getheader('Location'); r.read(); c.close()
    return r.status, loc


def check_redirects():
    rs = routes.routes()
    bad = []
    n = 0
    for r in rs:
        if not r['url']: continue
        for src in {'/' + r['old'], '/' + r['file']}:
            if src == r['url']: continue
            for q in ('', '?code=UT-ABCD2345&email=budi%40example.com&q=bromo'):
                st, loc = head(src + q); n += 1
                want = r['url'] + q
                if st != 301 or loc not in (want, HOST.scheme + '://' + HOST.netloc + want): bad.append((src + q, st, loc))
    for old, url in routes.LEGACY_REDIRECTS.items():
        st, loc = head('/' + old + '?q=x'); n += 1
        if st != 301 or not loc.endswith(url + '?q=x'): bad.append((old, st, loc))
    for old, url in routes.EXTRA_REDIRECTS.items():
        st, loc = head(old); n += 1
        if st != 301: bad.append((old, st, loc))
    ok(f'redirect 301 URL lama -> baru ({n} pengecekan, query/kode/email terjaga)', not bad, bad[:5])
    st, _ = head('/halaman-tidak-ada'); ok('URL tak dikenal -> 404', st == 404)


def page_checks(pg, url, errs):
    resp = pg.goto(BASE + url, wait_until='load')
    pg.wait_for_timeout(250)
    # gulir agar gambar lazy termuat
    pg.evaluate("async()=>{for(let y=0;y<document.body.scrollHeight;y+=700){window.scrollTo(0,y);await new Promise(r=>setTimeout(r,25))}window.scrollTo(0,0)}")
    pg.wait_for_timeout(400)
    # tunggu gambar lazy selesai dimuat (maks 1,2 dtk) sebelum menilai rusak/tidak
    pg.evaluate("""()=>new Promise(res=>{const t0=Date.now();const chk=()=>{const pend=[...document.images].filter(i=>i.currentSrc&&!(i.complete&&i.naturalWidth>0));if(!pend.length||Date.now()-t0>1200)res();else setTimeout(chk,100)};chk()})""")
    broken = pg.evaluate("""()=>[...document.images].filter(i=>i.currentSrc&&!(i.complete&&i.naturalWidth>0)).map(i=>i.currentSrc)""")
    # gambar lazy di luar layar bisa belum terpicu: yang dinilai rusak hanya bila berkasnya sendiri gagal dimuat (status != 200)
    broken = [u for u in broken if pg.request.get(u).status != 200]
    return resp.status, broken


def main():
    check_redirects()
    urls = [r['url'] for r in routes.routes() if r['url']]
    with sync_playwright() as p:
        b = p.chromium.launch()
        links = set()
        for name, vp, mobile in (('desktop', {'width': 1366, 'height': 800}, False), ('tablet', {'width': 820, 'height': 1180}, True), ('mobile', {'width': 390, 'height': 844}, True)):
            ctx = b.new_context(viewport=vp, is_mobile=mobile, has_touch=mobile)
            pg = ctx.new_page()
            errs, failed = [], []
            pg.on('pageerror', lambda e: errs.append(str(e)))
            pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
            pg.on('response', lambda r: failed.append((r.status, r.url)) if r.status >= 400 and not r.url.endswith('favicon.ico') else None)
            bad_status, bad_img = [], {}
            for u in urls:
                st, broken = page_checks(pg, u, errs)
                if st != 200: bad_status.append((u, st))
                if broken: bad_img[u] = broken[:2]
                if name == 'desktop':
                    for h in pg.eval_on_selector_all('a[href]', 'els=>els.map(a=>a.getAttribute("href"))'): links.add(h)
            ok(f'[{name}] {len(urls)} halaman status 200', not bad_status, bad_status[:5])
            ok(f'[{name}] tanpa gambar rusak', not bad_img, list(bad_img.items())[:3])
            ok(f'[{name}] tanpa error JS/konsol', not errs, errs[:4])
            ok(f'[{name}] tanpa aset gagal (>=400)', not failed, failed[:4])
            ctx.close()
        # tautan internal
        internal = sorted({l for l in links if l.startswith('/') and not l.startswith('//')})
        ext_html = [l for l in links if l and re.search(r'\.html($|[?#])', l)]
        ctx = b.new_context(); pg = ctx.new_page(); badl = []
        for l in internal:
            path = l.split('#')[0]
            if not path: continue
            r = pg.request.get(BASE + path)
            if r.status != 200: badl.append((l, r.status))
        ok(f'{len(internal)} tautan internal unik valid (200)', not badl, badl[:5])
        ok('tidak ada tautan .html tersisa', not ext_html, ext_html[:5])
        rel = [l for l in links if l and not l.startswith(('/', '#', 'http', 'mailto', 'tel', 'javascript'))]
        ok('tidak ada tautan relatif', not rel, rel[:5])
        ctx.close()
        features(b)
        b.close()
    bad = [n for n, c in RES if not c]
    print(f'\nRINGKASAN: {len(RES) - len(bad)}/{len(RES)} lolos', '| GAGAL: ' + '; '.join(bad) if bad else '')
    sys.exit(1 if bad else 0)


def features(b):
    for label, vp, mobile in (('desktop', {'width': 1366, 'height': 800}, False), ('mobile', {'width': 390, 'height': 844}, True)):
        ctx = b.new_context(viewport=vp, is_mobile=mobile, has_touch=mobile, accept_downloads=False)
        pg = ctx.new_page(); errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
        pg.goto(BASE + '/'); pg.wait_for_load_state('networkidle')
        pg.evaluate("document.documentElement.style.scrollBehavior='auto'")
        # autocomplete
        inp = pg.locator('#s-q'); inp.scroll_into_view_if_needed(); inp.click(); inp.type('bromo'); pg.wait_for_timeout(200)
        hrefs = pg.eval_on_selector_all('.ac-opt', 'e=>e.map(a=>a.getAttribute("href"))')
        ok(f'[{label}] autocomplete -> URL bersih', '/destinations/gunung-bromo' in hrefs and '/trips/bromo-sunrise-escape' in hrefs, hrefs)
        inp.press('ArrowDown'); inp.press('Enter'); pg.wait_for_url('**/destinations/gunung-bromo'); ok(f'[{label}] autocomplete keyboard (Enter) membuka destinasi', True)
        # slider beranda
        pg.goto(BASE + '/'); pg.wait_for_load_state('networkidle')
        th = pg.locator('[data-hero-thumb]'); th.nth(2).click(); pg.wait_for_timeout(1700)
        link = pg.eval_on_selector('[data-hero-link]', 'a=>a.getAttribute("href")')
        ok(f'[{label}] slider beranda ganti slide + tautan URL bersih', link == '/trips/raja-ampat-wayag-piaynemo', link)
        # cari beranda (fungsi lama)
        pg.fill('#s-q', 'bali'); pg.press('#s-q', 'Escape'); pg.click('.hs-search__btn'); pg.wait_for_url('**/open-trip?q=bali*')
        ok(f'[{label}] cari beranda -> /open-trip?q=bali', 'q=bali' in pg.url, pg.url)
        pg.wait_for_load_state('networkidle')
        cnt = pg.evaluate("[...document.querySelectorAll('a[data-trip]:not(.d-none)')].length")
        ok(f'[{label}] open-trip menyaring q=bali', cnt == 1, cnt)
        # filter/urut/paginasi
        pg.goto(BASE + '/open-trip'); pg.wait_for_load_state('networkidle')
        ok(f'[{label}] open-trip 15 trip, paginasi 9/halaman', pg.evaluate("[...document.querySelectorAll('a[data-trip]:not(.d-none)')].length") == 9 and '15' in pg.inner_text('.trip-count'))
        pg.goto(BASE + '/open-trip?page=2&sort=termurah'); pg.wait_for_load_state('networkidle')
        first = pg.evaluate("[...document.querySelectorAll('a[data-trip]:not(.d-none)')].map(a=>a.getAttribute('href'))")
        ok(f'[{label}] halaman 2 + urut termurah ({len(first)} kartu, tautan /trips/..)', len(first) == 6 and all(h.startswith('/trips/') for h in first), first)
        pg.goto(BASE + '/open-trip?category[]=bahari&sort=termahal'); pg.wait_for_load_state('networkidle')
        ok(f'[{label}] filter kategori bahari = 5 trip', pg.evaluate("[...document.querySelectorAll('a[data-trip]:not(.d-none)')].length") == 5)
        # destinasi filter provinsi
        pg.goto(BASE + '/destinations?provinsi=Bali'); pg.wait_for_load_state('networkidle')
        ok(f'[{label}] destinasi filter provinsi (Bali=1)', pg.evaluate("[...document.querySelectorAll('[data-province]:not(.d-none)')].length") == 1)
        # bahasa EN
        pg.goto(BASE + '/about'); pg.wait_for_load_state('networkidle')
        pg.evaluate("localStorage.setItem('ut_lang','en')"); pg.reload(); pg.wait_for_load_state('networkidle'); pg.wait_for_timeout(500)
        ok(f'[{label}] bahasa EN di /about', 'About' in pg.inner_text('main') or 'Our' in pg.inner_text('main') or pg.evaluate('document.documentElement.lang') == 'en')
        ok(f'[{label}] kamus EN dimuat (/assets/js/i18n-en.*.js)', pg.evaluate("[...performance.getEntriesByType('resource')].some(r=>/\\/assets\\/js\\/i18n-en\\.[0-9a-f]{8}\\.js/.test(r.name))"))
        pg.evaluate("localStorage.removeItem('ut_lang')")
        # detail trip: lightbox + tombol Pesan
        pg.goto(BASE + '/trips/bromo-sunrise-escape'); pg.wait_for_load_state('networkidle')
        wa = pg.eval_on_selector_all('[data-wa-link]', 'e=>e.map(a=>a.href)')
        ok(f'[{label}] tautan WhatsApp trip', wa and all('wa.me/6285123607821' in h for h in wa), wa[:1])
        pg.locator('[data-lightbox]').first.click(); pg.wait_for_timeout(300)
        ok(f'[{label}] lightbox terbuka', pg.evaluate("document.getElementById('lightbox').classList.contains('open')")); pg.keyboard.press('Escape')
        # BOOKING -> CHECKOUT -> INVOICE
        pg.goto(BASE + '/trips/bromo-sunrise-escape'); pg.wait_for_load_state('networkidle')
        pg.locator('input[name="schedule"]').nth(1).check(force=True); pg.select_option('#bk-people', '2')
        bk = pg.eval_on_selector('[data-book-link]', 'a=>a.getAttribute("href")')
        ok(f'[{label}] tombol Pesan Sekarang -> /bookings/... (jadwal+peserta terbawa)', bk.startswith('/bookings/bromo-sunrise-escape?') and 'people=2' in bk, bk)
        pg.goto(BASE + bk); pg.wait_for_load_state('networkidle')
        ok(f'[{label}] booking: jadwal & jumlah peserta terisi dari URL', pg.input_value('#participants_count') == '2')
        pg.fill('#contact_name', 'Budi Santoso'); pg.fill('#contact_email', 'budi@example.com'); pg.fill('#contact_phone', '081234567890')
        names = pg.locator('input[name$="[name]"]'); names.nth(0).fill('Budi Santoso'); names.nth(1).fill('Siti Aminah')
        pg.check('#agree', force=True); pg.click('#bookingForm button[type=submit]')
        pg.wait_for_url('**/checkout?code=UT-*'); code = urllib.parse.parse_qs(urllib.parse.urlsplit(pg.url).query)['code'][0]
        ok(f'[{label}] booking -> /checkout?code={code}', True)
        pg.wait_for_selector('.pay-radio', state='attached'); pg.locator('label[for="pm-qris"]').click()
        pg.wait_for_function("!document.getElementById('payBtn').disabled"); pg.click('#payBtn')
        pg.wait_for_url('**/invoice?code=' + code, timeout=8000)
        pg.wait_for_selector('.invoice')
        txt = pg.inner_text('.invoice')
        ok(f'[{label}] invoice Lunas + data pemesan + localStorage', 'Lunas' in txt and 'Budi Santoso' in txt and 'Siti Aminah' in txt and 'Bromo Sunrise' in txt and pg.evaluate("!!JSON.parse(localStorage.getItem('ut_bookings'))['" + code + "']"))
        pg.goto(BASE + '/checkout?code=' + code); pg.wait_for_url('**/invoice?code=' + code); ok(f'[{label}] checkout pesanan lunas -> alih ke invoice', True)
        # kontak + private trip
        pg.goto(BASE + '/contact'); pg.wait_for_load_state('networkidle'); pg.click('#contactForm button[type=submit]'); pg.wait_for_timeout(200)
        ok(f'[{label}] validasi form kontak', pg.locator('#c-name.is-invalid').count() == 1)
        pg.goto(BASE + '/private-trip'); pg.wait_for_load_state('networkidle')
        pg.fill('#pt-name', 'Dewi'); pg.fill('#pt-phone', '081234567890'); pg.fill('#pt-email', 'dewi@example.com'); pg.fill('#pt-people', '5'); pg.click('form:has(#pt-name) button[type=submit]'); pg.wait_for_timeout(300)
        ok(f'[{label}] form private trip sukses (kode PT-)', 'PT-' in pg.inner_text('[data-pt-alert]'))
        # artikel salin tautan
        pg.goto(BASE + '/articles/panduan-liburan-labuan-bajo'); pg.wait_for_load_state('networkidle')
        ok(f'[{label}] artikel: progres baca + tombol bagikan', pg.locator('[data-read-progress]').count() == 1 and pg.locator('a[href*="wa.me/?text"]').count() >= 1)
        ok(f'[{label}] tanpa error JS selama uji fitur', not errs, errs[:4])
        ctx.close()


if __name__ == '__main__':
    main()
