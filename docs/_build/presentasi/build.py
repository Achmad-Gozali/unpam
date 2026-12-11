# -*- coding: utf-8 -*-
# Membuat docs/PANDUAN_PRESENTASI_UNPAM_TRIP.pdf dari content.py (HTML -> PDF via Playwright)
import re, sys, html
from pathlib import Path
from PIL import Image
sys.path.insert(0, str(Path(__file__).parent))
from content import CH

ROOT = Path(__file__).resolve().parents[3]
DOCS = ROOT / 'docs'; SHOTS = DOCS / 'screenshots'; BUILD = Path(__file__).parent
OUT = DOCS / 'PANDUAN_PRESENTASI_UNPAM_TRIP.pdf'
G, Y, B, DK = '#6d8043', '#f7e08a', '#a65d12', '#2b3320'
logo = BUILD / 'logo.png'
Image.open(ROOT / 'assets/images/logo/logo-unpam-sm.webp').convert('RGBA').save(logo)

slug = lambda s: re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')
E = lambda s: s.replace(' & ', ' &amp; ')

def img(name):
    p = SHOTS / f'{name}.jpg'
    assert p.exists(), name
    return p.as_uri()

# ---------- diagram ----------
def flow(steps, cls=''):
    out = ['<div class="flow %s">' % cls]
    for i, (t, s) in enumerate(steps):
        out.append(f'<div class="fb"><div class="fn">{i+1}</div><b>{t}</b><span>{s}</span></div>')
        if i < len(steps) - 1: out.append('<div class="fa">&#9654;</div>')
    out.append('</div>')
    return ''.join(out)

FLOW_JOURNEY = flow([('Beranda', 'Kenali UNPAM TRIP, lihat slider'), ('Open Trip', 'Cari, filter, urutkan'), ('Detail Paket', 'Itinerary, galeri, ulasan'), ('Booking', 'Isi data dan peserta'), ('Checkout', 'Pilih metode bayar'), ('Invoice', 'Status Lunas, cetak')])
FLOW_BOOK = flow([('Pilih jadwal', 'Dari kartu pemesanan di detail paket'), ('Isi formulir', 'Pemesan + peserta'), ('Pesanan dibuat', 'Kode UT-..., status Menunggu'), ('Bayar (simulasi)', '5 metode, 12 jam'), ('Invoice Lunas', 'Cetak / simpan PDF')], 'f5')

SITEMAP = '''<div class="smap">
<div class="sm-root">UNPAM TRIP<small>index.html</small></div>
<div class="sm-cols">
<div class="sm-c"><h4>Menemukan</h4><div>Destinasi <small>1 + 13 detail</small></div><div>Wisata Indonesia <small>1</small></div><div>Artikel <small>1 + 8 isi</small></div></div>
<div class="sm-c"><h4>Memilih</h4><div>Open Trip <small>1</small></div><div>Detail Paket <small>15</small></div></div>
<div class="sm-c"><h4>Memesan</h4><div>Booking <small>15</small></div><div>Checkout <small>1</small></div><div>Invoice <small>1</small></div></div>
<div class="sm-c"><h4>Bertanya</h4><div>Private Trip <small>1</small></div><div>Kontak Kami <small>1</small></div><div>Tentang Kami <small>1</small></div></div>
<div class="sm-c"><h4>Lainnya</h4><div>3 Kebijakan</div><div>404</div><div>5 pengalihan</div></div>
</div></div>'''

# ---------- render blocks ----------
def render_page(d):
    t = [f'<section class="pg"><div class="pg-h"><span class="pg-t">{E(d["judul"])}</span><code>{d["file"]}</code></div>']
    t.append(f'<div class="pg-b"><h5>Fungsi halaman</h5><p>{d["fungsi"]}</p>')
    t.append('<h5>Isi dan fitur</h5><ul>' + ''.join(f'<li>{x}</li>' for x in d['fitur']) + '</ul>')
    t.append('<h5>Tombol dan aksi</h5><table class="bt"><tbody>' + ''.join(f'<tr><td class="k">{E(a)}</td><td>{b}</td></tr>' for a, b in d['tombol']) + '</tbody></table>')
    t.append(f'<div class="say"><div class="sl">Contoh penjelasan lisan</div><p>&ldquo;{d["say"]}&rdquo;</p></div></div></section>')
    return ''.join(t)

def render_table(hdr, rows):
    return '<table class="t"><thead><tr>' + ''.join(f'<th>{h}</th>' for h in hdr) + '</tr></thead><tbody>' + ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows) + '</tbody></table>'

figcount = {}
def render_fig(figs, chap):
    items = []
    for n, c in figs:
        figcount[chap] = figcount.get(chap, 0) + 1
        items.append(f'<figure><img src="{img(n)}"><figcaption><b>Gambar {chap}.{figcount[chap]}</b> &mdash; {E(c)}</figcaption></figure>')
    return items[0] if len(items) == 1 else f'<div class="row r{len(items)}">' + ''.join(items) + '</div>'

heads = []  # (level, text, id)
def build_body():
    heads.clear(); figcount.clear()
    out = []
    for ch_title, blocks in CH:
        cid = slug(ch_title); chap = re.match(r'Bab (\d+)', ch_title).group(1)
        heads.append((1, ch_title, cid))
        ttl = E(re.sub(r'^Bab \d+\. ', '', ch_title))
        out.append(f'<h1 id="{cid}"><span class="bn">{chap}</span>{ttl}</h1>')
        if chap == '1': out.append('<div class="dia"><div class="dt">Perjalanan pengunjung di website</div>' + FLOW_JOURNEY + '</div>')
        if chap == '2': out.append('<div class="dia"><div class="dt">Peta kelompok halaman</div>' + SITEMAP + '</div>')
        if chap == '8': out.append('<div class="dia"><div class="dt">Alur pemesanan</div>' + FLOW_BOOK + '</div>')
        for b in blocks:
            k = b[0]
            if k == 'h2':
                hid = slug(b[1]); heads.append((2, b[1], hid)); out.append(f'<h2 id="{hid}">{E(b[1])}</h2>')
            elif k == 'p': out.append(f'<p>{b[1]}</p>')
            elif k == 'ul': out.append('<ul>' + ''.join(f'<li>{x}</li>' for x in b[1]) + '</ul>')
            elif k == 'note': out.append(f'<div class="note">{b[1]}</div>')
            elif k == 'table': out.append(render_table(b[1], b[2]))
            elif k == 'fig': out.append(render_fig(b[1], chap))
            elif k == 'page':
                d = b[1]; hid = 'h-' + slug(d['judul'] + d['file'])
                heads.append((2, d['judul'] + ' (' + re.sub(r'&lt;|&gt;', '', d['file']).split(' ')[0] + ')', hid))
                out.append(f'<div id="{hid}"></div>' + render_page(d))
            elif k == 'qa':
                out.append('<div class="qa">' + ''.join(f'<div class="qi"><div class="q"><span>{i+1}</span>{E(q)}</div><div class="a">{a}</div></div>' for i, (q, a) in enumerate(b[1])) + '</div>')
    return '\n'.join(out)

CSS = f"""
@font-face{{font-family:'PJS';src:url('{(ROOT/'assets/fonts').as_uri()}/plus-jakarta-sans-latin-wght-normal.woff2');font-weight:200 800}}
@page{{size:A4;margin:24mm 18mm 22mm 18mm;
 @top-left{{content:'Panduan Presentasi UNPAM TRIP';font:600 8.5pt PJS;color:{G};border-bottom:.6pt solid #cfd8bd;padding-bottom:3mm;vertical-align:bottom;width:60%}}
 @top-right{{content:'Pemrograman Web';font:500 8.5pt PJS;color:#777;border-bottom:.6pt solid #cfd8bd;padding-bottom:3mm;vertical-align:bottom}}
 @bottom-left{{content:'Universitas Pamulang · Data demonstrasi akademik';font:500 8pt PJS;color:#888}}
 @bottom-right{{content:'Halaman ' counter(page);font:600 8.5pt PJS;color:{G}}}}}
@page cover{{margin:0;@top-left{{content:none;border:0}}@top-right{{content:none;border:0}}@bottom-left{{content:none}}@bottom-right{{content:none}}}}
*{{box-sizing:border-box}}
body{{font:10.3pt/1.6 PJS,'Segoe UI',sans-serif;color:#2a2f24;margin:0}}
.cover{{page:cover;height:297mm;width:210mm;position:relative;background:linear-gradient(160deg,{G} 0%,#55662f 60%,#3f4d22 100%);color:#fff;page-break-after:always;overflow:hidden}}
.cover:before{{content:'';position:absolute;right:-60mm;top:-40mm;width:170mm;height:170mm;border-radius:50%;background:rgba(247,224,138,.12)}}
.cover:after{{content:'';position:absolute;left:-50mm;bottom:-70mm;width:150mm;height:150mm;border-radius:50%;background:rgba(255,255,255,.07)}}
.cover .in{{position:absolute;left:22mm;right:22mm;top:30mm;z-index:2}}
.cover img.logo{{width:40mm;height:auto;background:#fff;border-radius:7mm;padding:3mm}}
.cover .brand{{margin-top:10mm;font-size:14pt;letter-spacing:.35em;font-weight:700;color:{Y}}}
.cover h1{{all:unset;display:block;font-size:30pt;line-height:1.1;margin:5mm 0 4mm;font-weight:800;color:#fff}}
.cover .sub{{font-size:12.5pt;font-weight:500;max-width:95mm;opacity:.95}}
.cover .bar{{width:30mm;height:2mm;background:{Y};margin:8mm 0;border-radius:2mm}}
.cover .meta{{position:absolute;left:22mm;right:22mm;bottom:16mm;z-index:2;font-size:10pt;line-height:1.7}}
.cover .meta b{{color:{Y}}}
.cover .s1{{position:absolute;right:16mm;top:112mm;width:54mm;z-index:2;border-radius:5mm;box-shadow:0 8mm 14mm rgba(0,0,0,.35);border:1.2mm solid #fff}}
.cover .s2{{position:absolute;left:22mm;top:172mm;width:92mm;z-index:2;border-radius:3mm;box-shadow:0 8mm 14mm rgba(0,0,0,.35);border:1mm solid #fff}}
h1{{font-size:21pt;color:{G};font-weight:800;margin:0 0 6mm;padding-bottom:3mm;border-bottom:1.2mm solid {Y};page-break-before:always;break-after:avoid;display:flex;align-items:center;gap:4mm}}
h1 .bn{{background:{G};color:#fff;border-radius:3mm;min-width:12mm;height:12mm;display:inline-flex;align-items:center;justify-content:center;font-size:16pt}}
h1.toc-h{{display:block}}
h2{{font-size:13.5pt;color:{B};font-weight:700;margin:8mm 0 3mm;break-after:avoid}}
p{{margin:0 0 3mm;orphans:3;widows:3}}
ul{{margin:0 0 4mm;padding-left:5.5mm}} li{{margin-bottom:1.3mm}}
code{{background:#f1f3ea;padding:.3mm 1.4mm;border-radius:1mm;font-size:8.6pt}}
table.t{{border-collapse:collapse;width:100%;margin:2mm 0 5mm;font-size:9pt}}
thead{{display:table-header-group}} tr{{break-inside:avoid}}
.t th{{background:{G};color:#fff;text-align:left;padding:2mm 2.5mm;font-weight:700}}
.t td:last-child{{}} .t td{{padding:1.8mm 2.5mm;border-bottom:.3mm solid #dfe5d0;vertical-align:top}}
.t tr:nth-child(even) td{{background:#f7f9f1}}
.note{{margin:3mm 0 5mm;padding:3mm 4mm;background:#fff8dc;border-left:1.6mm solid {Y};border-radius:0 2mm 2mm 0;break-inside:avoid;font-size:9.6pt}}
figure{{margin:3mm 0 5mm;break-inside:avoid;text-align:center}}
figure img{{width:auto;max-width:100%;max-height:150mm;margin:0 auto;border:.3mm solid #cfd5c0;border-radius:2mm;display:block}}
figcaption{{font-size:8.3pt;color:#555;margin-top:1.5mm}} figcaption b{{color:{G}}}
.row{{display:flex;gap:4mm;justify-content:center;align-items:flex-start;margin:3mm 0 5mm;break-inside:avoid}}
.row figure{{margin:0;flex:1;min-width:0}}
.row figure img{{width:100%;max-height:none}}
.row.r3 figure img{{max-height:120mm;object-fit:cover;object-position:top}}
.pg{{border:.4mm solid #cfd8bd;border-radius:3mm;margin:4mm 0 6mm;overflow:hidden}}
.pg-h{{background:linear-gradient(90deg,{G},#55662f);color:#fff;padding:3mm 4mm;display:flex;justify-content:space-between;align-items:center;gap:3mm;break-after:avoid}}
.pg-t{{font-weight:800;font-size:12.5pt}} .pg-h code{{background:rgba(255,255,255,.18);color:#fff;font-size:8pt}}
.pg-b{{padding:3mm 4.5mm 4mm}} .pg-b h5{{margin:3mm 0 1.5mm;font-size:9.5pt;color:{B};text-transform:uppercase;letter-spacing:.06em;break-after:avoid}}
.pg-b p{{margin:0 0 2mm}} .pg-b ul{{margin-bottom:2mm;font-size:9.6pt}}
table.bt{{border-collapse:collapse;width:100%;font-size:9.2pt}} .bt td{{padding:1.2mm 2mm;border-bottom:.3mm solid #e6ebda;vertical-align:top}}
.bt td.k{{width:34%;font-weight:700;color:{DK};background:#f4f7ec}}
.say{{margin-top:3.5mm;background:#eef4e0;border:.4mm solid #c9d7a8;border-radius:2.5mm;padding:2.5mm 3.5mm;break-inside:avoid}}
.say .sl{{font-size:8pt;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:{G};margin-bottom:1mm}}
.say p{{font-style:italic;margin:0;font-size:9.8pt}}
.dia{{margin:2mm 0 6mm;padding:4mm;border:.4mm dashed #b9c79a;border-radius:3mm;background:#fafcf4;break-inside:avoid}}
.dia .dt{{font-size:8.5pt;font-weight:800;color:{G};text-transform:uppercase;letter-spacing:.08em;margin-bottom:3mm}}
.flow{{display:flex;align-items:stretch;gap:1.2mm}}
.fb{{flex:1;background:#fff;border:.4mm solid #cfd8bd;border-top:1.2mm solid {G};border-radius:2mm;padding:2mm;text-align:center;font-size:8.6pt;line-height:1.3;position:relative}}
.fb b{{display:block;color:{DK};font-size:9.4pt;margin-bottom:1mm}} .fb span{{color:#666;font-size:7.8pt;display:block}}
.fn{{position:absolute;top:-3.4mm;left:50%;transform:translateX(-50%);background:{Y};color:{DK};border-radius:50%;width:5mm;height:5mm;font-size:7.5pt;font-weight:800;line-height:5mm}}
.fb{{padding-top:3.2mm}}
.fa{{align-self:center;color:{G};font-size:8pt}}
.smap{{text-align:center}} .sm-root{{display:inline-block;background:{G};color:#fff;font-weight:800;padding:2mm 8mm;border-radius:2mm;font-size:11pt}} .sm-root small{{display:block;font-weight:400;font-size:7.5pt;opacity:.85}}
.sm-cols{{display:flex;gap:2.5mm;margin-top:4mm;border-top:.4mm solid #b9c79a;padding-top:4mm}}
.sm-c{{flex:1;text-align:left}} .sm-c h4{{margin:0 0 1.5mm;background:{Y};color:{DK};font-size:8.5pt;padding:1mm 2mm;border-radius:1.5mm;text-align:center}}
.sm-c div{{background:#fff;border:.3mm solid #cfd8bd;border-radius:1.5mm;padding:1.2mm 2mm;margin-bottom:1.2mm;font-size:8.3pt;font-weight:600}} .sm-c small{{display:block;color:#777;font-weight:400;font-size:7.3pt}}
.toc{{list-style:none;padding:0;margin:0}}
.toc li{{display:flex;align-items:baseline;margin:0;padding:.25mm 0;font-size:9pt}}
.toc .t{{flex:0 1 auto}} .toc .d{{flex:1;border-bottom:.35mm dotted #aab396;margin:0 2mm;transform:translateY(-1mm)}} .toc .n{{flex:none;font-weight:600;color:{G}}}
.toc .c1{{font-weight:700;margin-top:1.4mm;color:{DK}}} .toc .c2{{padding-left:7mm;font-size:8.4pt}}
.qa .qi{{break-inside:avoid;margin-bottom:3.2mm;border:.3mm solid #dfe5d0;border-radius:2.5mm;overflow:hidden}}
.qa .q{{background:#f4f7ec;font-weight:700;padding:2mm 3mm;display:flex;gap:2.5mm;align-items:baseline;font-size:9.8pt}}
.qa .q span{{background:{G};color:#fff;border-radius:50%;min-width:5.5mm;height:5.5mm;text-align:center;font-size:7.5pt;line-height:5.5mm;flex:none}}
.qa .a{{padding:2mm 3mm 2.4mm 11mm;font-size:9.6pt}}
"""

def html_doc(pages=None):
    body = build_body()
    toc = ['<ul class="toc">']
    for lv, t, hid in heads:
        if lv == 2 and not hid.startswith('h-'): continue
        toc.append(f'<li class="c{lv}"><span class="t">{E(t)}</span><span class="d"></span><span class="n">{(pages or {}).get(hid, "")}</span></li>')
    toc.append('</ul>')
    cover = f"""<section class="cover"><div class="in"><img class="logo" src="{logo.as_uri()}"><div class="brand">UNPAM TRIP</div>
<h1>PANDUAN<br>PRESENTASI<br>WEBSITE<br>UNPAM TRIP</h1><div class="bar"></div><div class="sub">Memahami fungsi setiap halaman dan cara menjelaskannya saat presentasi</div></div>
<img class="s2" src="{img('d01-beranda-hero')}"><img class="s1" src="{img('m01-beranda')}">
<div class="meta"><b>Mata kuliah Pemrograman Web</b><br>Universitas Pamulang, Tangerang Selatan<br>Desember 2026 &middot; Mencakup 65 halaman HTML + 5 redirect<br>Seluruh data adalah data demonstrasi akademik. Pembayaran hanya simulasi.</div></section>"""
    return f'<!doctype html><html lang="id"><head><meta charset="utf-8"><title>Panduan Presentasi Website UNPAM TRIP</title><style>{CSS}</style></head><body>{cover}<h1 class="toc-h" id="daftar-isi">Daftar Isi</h1>{"".join(toc)}{body}</body></html>'

def build():
    from playwright.sync_api import sync_playwright
    import pymupdf
    hp = BUILD / 'panduan.html'
    norm = lambda s: re.sub(r'\s+', ' ', s)
    def render(pages):
        hp.write_text(html_doc(pages), encoding='utf8')
        with sync_playwright() as p:
            b = p.chromium.launch(); pg = b.new_page(); pg.goto(hp.as_uri()); pg.wait_for_load_state('networkidle'); pg.wait_for_timeout(800)
            pg.pdf(path=str(OUT), prefer_css_page_size=True, print_background=True); b.close()
    def locate():
        doc = pymupdf.open(str(OUT)); t2 = [norm(p.get_text()) for p in doc]; res = {}
        cur = next(i for i in range(2, len(doc)) if '1 Gambaran Umum Website' in t2[i])
        for lv, t, hid in heads:
            if lv == 1:
                m = re.match(r'Bab (\d+)\. (.*)', t); key = m.group(1) + ' ' + m.group(2)
            else:
                key = re.sub(r' \([^)]*\)$', '', t) if hid.startswith('h-') else t
            key = key.replace('&amp;', '&')
            for i in range(cur, len(doc)):
                if key in t2[i]: res[hid] = i + 1; cur = i; break
        return res
    render(None)
    pages = locate(); render(pages)
    for _ in range(3):
        p2 = locate()
        if p2 == pages: break
        pages = p2; render(pages)
    assert locate() == pages, 'daftar isi bergeser'
    print('halaman PDF:', len(pymupdf.open(str(OUT))), '| tanpa nomor:', [h[1] for h in heads if h[2] not in pages])

if __name__ == '__main__':
    build()
