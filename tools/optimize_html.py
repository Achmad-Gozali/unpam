"""Pasca-proses HTML hasil build_site.py untuk performa (idempoten, aman dijalankan berulang):
 - 4 <link> CSS lama -> 1 site.css, 5 <script> lama -> 1 site.js (bila masih ada)
 - buang <link rel=preload href="#"> yang rusak; tambah preload font kritis & gambar banner (LCP)
 - logo-unpam-sm -> logo-unpam-xs (kecuali tentang-kami: logo besar)
 - tambah width/height pada <img> lokal agar tidak ada layout shift
Nama berkas hash diatur oleh tools/bundle.py."""
import re, os, sys, pathlib
from PIL import Image
ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'tools'))
import routes
OLD_CSS = ['fa', 'base', 'app']; OLD_JS = ['app', 'hero-tint', 'pages', 'i18n']
FONT1 = '<link rel="preload" href="/assets/fonts/plus-jakarta-sans-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>'
FONT2 = '<link rel="preload" href="/assets/fonts/fa-solid-900.woff2" as="font" type="font/woff2" crossorigin>'
SITE_CSS = re.compile(r'<link href="/?assets/css/site(?:\.[0-9a-f]{8})?\.css" rel="stylesheet"\s*/?>')


def run():
    os.chdir(ROOT)
    dims = {}
    def dim(path):
        if path not in dims:
            try: dims[path] = Image.open(path).size
            except Exception: dims[path] = None
        return dims[path]
    changed = 0
    for f in routes.html_files():
        t = o = open(f, encoding='utf8', newline='').read()
        # 1) legacy -> bundel
        if 'assets/css/fonts.css' in t:  # HTML mentah hasil generator lama
            for n in OLD_CSS: t = re.sub(r'<link href="assets/css/%s\.css" rel="stylesheet"\s*/?>' % n, '', t)
            t = re.sub(r'<link href="assets/css/fonts\.css" rel="stylesheet"\s*/?>', '<link href="/assets/css/site.css" rel="stylesheet"/>', t)
        if 'assets/js/ui.js' in t:
            for n in OLD_JS: t = re.sub(r'<script defer(?:="")? src="assets/js/%s\.js"></script>' % n, '', t)
            t = re.sub(r'<script defer(?:="")? src="assets/js/ui\.js"></script>', '<script defer src="/assets/js/site.js"></script>', t)
        # 2) preload
        t = re.sub(r'<link as="style" href="#" rel="preload"\s*/?>(?:\s*</link>)?', '', t)
        m = SITE_CSS.search(t)
        if m:
            add = ''
            if 'plus-jakarta-sans-latin-wght-normal.woff2" as="font"' not in t: add += FONT1 + FONT2
            t = re.sub(r'<link rel="preload" as="image" href="/?assets/images/hero/[^"]+"[^>]*>', '', t)
            m = SITE_CSS.search(t)  # posisi dihitung ulang setelah penghapusan
            # preload banner (LCP): varian kecil untuk layar <768px, penuh untuk desktop
            b = re.search(r"""class="page-banner[^"]*" style="[^"]*background-image:url\(['](/?assets/images/hero/([a-z]+)\.webp)[']\)""", t)
            if b:
                add += ('<link rel="preload" as="image" href="/assets/images/hero/%s-sm.webp" media="(max-width:767.98px)" fetchpriority="high">'
                        '<link rel="preload" as="image" href="/%s" media="(min-width:768px)" fetchpriority="high">') % (b.group(2), b.group(1).lstrip('/'))
            if add: t = t[:m.start()] + add + t[m.start():]
        # 3) logo
        if f != 'pages/about.html': t = t.replace('logo-unpam-sm.webp', 'logo-unpam-xs.webp')
        # 4) width/height
        def fix(mm):
            s = mm.group(0)
            if 'width=' in s: return s
            p = re.search(r'(?:src|data-src)="/?(assets/images/[^"]+\.webp)"', s)
            d = dim(p.group(1)) if p else None
            return s.replace('<img ', '<img width="%d" height="%d" ' % d, 1) if d else s
        t = re.sub(r'<img\b[^>]*>', fix, t)
        t = re.sub(r'(<img[^>]*?)height="960"([^>]*?)width="1280"', r'\1height="192"\2width="256"', t)
        t = re.sub(r'(<img[^>]*?)height="480"([^>]*?)width="640"', r'\1height="192"\2width="256"', t)
        # 5) slide hero pertama: srcset (960px untuk mobile) bila varian -md tersedia
        if f == 'index.html':
            def hero_srcset(mm):
                s = mm.group(0); p = re.search(r'src="/?(assets/images/trips/[a-z-]+/1)\.webp"', s)
                if 'fetchpriority="high"' not in s or 'srcset=' in s or not p or not os.path.exists(p.group(1) + '-md.webp'): return s
                return s.replace(p.group(0), '%s srcset="/%s-md.webp 960w, /%s.webp 1600w" sizes="100vw"' % (p.group(0), p.group(1), p.group(1)), 1)
            t = re.sub(r'<img[^>]*>', hero_srcset, t)
        # 6) checkout/invoice: <main> diisi JS -> cadangkan tinggi agar footer tidak melompat (CLS)
        if f in ('checkout.html', 'invoice.html'):
            t = re.sub(r'<main id="main"(?![^>]*style=)', '<main id="main" style="min-height:100vh"', t, count=1)
        # 7) tentang-kami: nomor langkah dihapus; padding-top kartu +44px menggantikan tinggi badge agar ukuran/posisi kartu tak berubah
        if f == 'pages/about.html':
            t = re.sub(r'<span aria-label="Langkah \d" class="ut-step-no">\d</span>', '', t)
            t = t.replace('<div class="ut-card--why ut-card--step">', '<div class="ut-card--why ut-card--step" style="padding-top:112px">')
        if t != o:
            open(f, 'w', encoding='utf8', newline='').write(t); changed += 1
    print('optimize_html:', changed, 'file diubah')


if __name__ == '__main__':
    run()
