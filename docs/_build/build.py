# Build MD, HTML->PDF, DOCX from manual.src.md
import re, sys, os, html, shutil
from pathlib import Path
from markdown_it import MarkdownIt
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent.parent
DOCS = ROOT/'docs'; BUILD = DOCS/'_build'; SHOTS = DOCS/'screenshots'
SRC = (BUILD/'manual.src.md').read_text(encoding='utf8')
TITLE = 'Manual Book Website UNPAM TRIP'
SUB = 'Panduan Penggunaan Website untuk Pengunjung'
VER = 'Versi 2.0 | Desember 2026'
G, Y, B, DK = '#6d8043', '#f7e08a', '#a65d12', '#2b3320'
md = MarkdownIt('commonmark', {'breaks': True}).enable('table')

# logo
logo_png = BUILD/'logo.png'
Image.open(ROOT/'assets/images/logo/logo-unpam-sm.webp').convert('RGBA').save(logo_png)

# ---- parse blocks
blocks = [b.strip('\n') for b in re.split(r'\n\s*\n', SRC) if b.strip()]
items = []   # ('h1'|'h2'|'fig'|'md', data)
chap = 0; fign = 0
for b in blocks:
    if b.startswith('# '):
        t = b[2:].strip(); m = re.match(r'Bab (\d+)\.', t)
        if m: chap = int(m.group(1)); fign = 0
        items.append(('h1', t))
    elif b.startswith('## '):
        items.append(('h2', b[3:].strip()))
    elif b.startswith('!['):
        figs = []
        for cap, name in re.findall(r'!\[(.*?)\]\((.*?)\)', b):
            fign += 1
            figs.append((f'Gambar {chap}.{fign}', cap, name))
        items.append(('fig', figs))
    else:
        items.append(('md', b))
heads = [(k, d) for k, d in items if k in ('h1', 'h2')]
slug = lambda s: re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')

# ================= MARKDOWN =================
def build_md():
    o = ['# MANUAL BOOK WEBSITE UNPAM TRIP', '', f'**{SUB}**', '', VER, '',
         'Universitas Pamulang, Tangerang Selatan', '',
         '> Seluruh data (harga, jadwal, rating, ulasan) adalah data demonstrasi akademik. Pembayaran hanya simulasi, bukan transaksi Midtrans produksi.', '',
         '## Daftar Isi', '']
    for k, d in heads:
        o.append(('- ' if k == 'h1' else '    - ') + f'[{d}](#{slug(d)})')
    o.append('')
    for k, d in items:
        if k == 'h1': o += ['', '---', '', f'<a id="{slug(d)}"></a>', f'# {d}', '']
        elif k == 'h2': o += [f'<a id="{slug(d)}"></a>', f'## {d}', '']
        elif k == 'md': o += [d, '']
        else:
            for no, cap, name in d:
                o += [f'![{no}. {cap}](screenshots/{name}.jpg)', '', f'*{no}. {cap}*', '']
    (DOCS/'MANUAL_BOOK_UNPAM_TRIP.md').write_text('\n'.join(o), encoding='utf8')

# ================= HTML / PDF =================
def img_uri(name): return (SHOTS/f'{name}.jpg').as_uri()
def build_html(toc_pages=None):
    fonts = (ROOT/'assets/fonts').as_uri()
    css = f"""
@font-face{{font-family:'PJS';src:url('{fonts}/plus-jakarta-sans-latin-wght-normal.woff2');font-weight:200 800}}
@page{{size:A4;margin:24mm 18mm 22mm 18mm;
 @top-left{{content:'Manual Book UNPAM TRIP';font:600 8.5pt PJS;color:{G};border-bottom:.6pt solid #cfd8bd;padding-bottom:3mm;vertical-align:bottom;width:60%}}
 @top-right{{content:'Panduan Penggunaan Website';font:500 8.5pt PJS;color:#777;border-bottom:.6pt solid #cfd8bd;padding-bottom:3mm;vertical-align:bottom}}
 @bottom-left{{content:'© 2026 UNPAM TRIP · Universitas Pamulang';font:500 8pt PJS;color:#888}}
 @bottom-right{{content:'Halaman ' counter(page);font:600 8.5pt PJS;color:{G}}}}}
@page cover{{margin:0;@top-left{{content:none;border:0}}@top-right{{content:none;border:0}}@bottom-left{{content:none}}@bottom-right{{content:none}}}}
*{{box-sizing:border-box}}
body{{font:10.5pt/1.62 PJS,'Segoe UI',sans-serif;color:#2a2f24;margin:0}}
.cover{{page:cover;height:297mm;width:210mm;position:relative;background:linear-gradient(160deg,{G} 0%,#55662f 60%,#3f4d22 100%);color:#fff;page-break-after:always;overflow:hidden}}
.cover:before{{content:'';position:absolute;right:-60mm;top:-40mm;width:170mm;height:170mm;border-radius:50%;background:rgba(247,224,138,.12)}}
.cover:after{{content:'';position:absolute;left:-50mm;bottom:-70mm;width:150mm;height:150mm;border-radius:50%;background:rgba(255,255,255,.07)}}
.cover .in{{position:absolute;left:24mm;right:24mm;top:34mm;z-index:2}}
.cover img.logo{{width:46mm;height:auto;background:#fff;border-radius:7mm;padding:3mm}}
.cover .brand{{margin-top:12mm;font-size:15pt;letter-spacing:.35em;font-weight:700;color:{Y}}}
.cover h1{{page-break-before:avoid;break-before:avoid;font-size:31pt;line-height:1.08;margin:6mm 0 4mm;font-weight:800;border:0;padding:0;color:#fff}}
.cover .sub{{font-size:13pt;font-weight:500;max-width:100mm;opacity:.95}}
.cover .bar{{width:30mm;height:2mm;background:{Y};margin:10mm 0;border-radius:2mm}}
.cover .meta{{position:absolute;left:24mm;right:24mm;bottom:18mm;z-index:2;font-size:10.5pt;line-height:1.7}}
.cover .meta b{{color:{Y}}}
.cover .shot{{position:absolute;right:14mm;bottom:48mm;width:54mm;z-index:2;border-radius:5mm;box-shadow:0 8mm 14mm rgba(0,0,0,.35);border:1.2mm solid #fff}}
h1{{font-size:22pt;color:{G};font-weight:800;margin:0 0 6mm;padding-bottom:3mm;border-bottom:1.2mm solid {Y};page-break-before:always;break-after:avoid}}
h1.toc-h{{page-break-before:always}}
h2{{font-size:14pt;color:{B};font-weight:700;margin:8mm 0 3mm;break-after:avoid}}
p{{margin:0 0 3mm;orphans:3;widows:3}}
ul,ol{{margin:0 0 4mm;padding-left:6mm}} li{{margin-bottom:1.2mm}}
code{{background:#f1f3ea;padding:.3mm 1.4mm;border-radius:1mm;font-size:9pt}}
table{{border-collapse:collapse;width:100%;margin:2mm 0 5mm;font-size:9.2pt;break-inside:auto}}
thead{{display:table-header-group}} tr{{break-inside:avoid}}
th{{background:{G};color:#fff;text-align:left;padding:2mm 2.5mm;font-weight:700}}
td{{padding:1.8mm 2.5mm;border-bottom:.3mm solid #dfe5d0;vertical-align:top}}
tr:nth-child(even) td{{background:#f7f9f1}}
blockquote{{margin:3mm 0 5mm;padding:3mm 4mm;background:#fff8dc;border-left:1.6mm solid {Y};border-radius:0 2mm 2mm 0;break-inside:avoid}}
blockquote p{{margin:0}}
figure{{margin:3mm 0 6mm;break-inside:avoid;text-align:center}}
figure img{{width:auto;max-width:92%;max-height:165mm;margin:0 auto;border:.3mm solid #cfd5c0;border-radius:2mm;display:block}}
figcaption{{font-size:8.8pt;color:#555;margin-top:2mm}} figcaption b{{color:{G}}}
.row{{display:flex;gap:4mm;justify-content:center;align-items:flex-start;margin:3mm 0 6mm;break-inside:avoid}}
.row figure{{margin:0;flex:1;max-width:60mm}} .row.r2 figure{{max-width:70mm}} .row.r3 figure{{max-width:52mm}}
.row figure img{{width:100%;max-width:100%;max-height:none}}
.toc{{list-style:none;padding:0;margin:0}}
.toc li{{display:flex;align-items:baseline;margin:0;padding:.9mm 0}}
.toc .t{{flex:0 1 auto}} .toc .d{{flex:1;border-bottom:.35mm dotted #aab396;margin:0 2mm;transform:translateY(-1mm)}} .toc .n{{flex:none;font-weight:600;color:{G}}}
.toc .c1{{font-weight:700;margin-top:2.2mm;color:{DK}}} .toc .c2{{padding-left:7mm;font-size:9.8pt}}
.fq p{{margin-bottom:4.5mm}} .fq p strong:first-child{{color:{G}}}
"""
    toc = ['<ul class="toc">']
    for k, d in heads:
        pg = (toc_pages or {}).get(d, '')
        toc.append(f'<li class="{"c1" if k=="h1" else "c2"}"><span class="t">{html.escape(d)}</span><span class="d"></span><span class="n">{pg}</span></li>')
    toc.append('</ul>')
    body = [f"""<section class="cover"><div class="in"><img class="logo" src="{logo_png.as_uri()}"><div class="brand">UNPAM TRIP</div>
<h1>MANUAL BOOK<br>WEBSITE<br>UNPAM TRIP</h1><div class="bar"></div><div class="sub">{SUB}</div></div>
<img class="shot" src="{img_uri('m01-beranda')}"><div class="meta"><b>{VER}</b><br>Universitas Pamulang, Tangerang Selatan<br>Seluruh data adalah data demonstrasi akademik. Pembayaran hanya simulasi.</div></section>"""]
    body.append('<h1 class="toc-h">Daftar Isi</h1>' + '\n'.join(toc))
    for k, d in items:
        if k == 'h1': body.append(f'<h1 id="{slug(d)}">{html.escape(d)}</h1>')
        elif k == 'h2': body.append(f'<h2 id="{slug(d)}">{html.escape(d)}</h2>')
        elif k == 'md':
            r = md.render(d)
            if d.startswith('**') and 'Bab 11' or False: pass
            body.append(r)
        else:
            figs = ''.join(f'<figure><img src="{img_uri(n)}"><figcaption><b>{no}.</b> {html.escape(c)}</figcaption></figure>' for no, c, n in d)
            body.append(figs if len(d) == 1 else f'<div class="row r{len(d)}">{figs}</div>')
    return f'<!doctype html><html lang="id"><head><meta charset="utf-8"><title>{TITLE}</title><style>{css}</style></head><body>' + '\n'.join(body) + '</body></html>'

def build_pdf():
    from playwright.sync_api import sync_playwright
    import pymupdf
    out = DOCS/'MANUAL_BOOK_UNPAM_TRIP.pdf'; hp = BUILD/'manual.html'
    def render(pages):
        hp.write_text(build_html(pages), encoding='utf8')
        with sync_playwright() as p:
            b = p.chromium.launch(); pg = b.new_page(); pg.goto(hp.as_uri()); pg.wait_for_load_state('networkidle'); pg.wait_for_timeout(800)
            pg.pdf(path=str(out), prefer_css_page_size=True, print_background=True); b.close()
    render(None)
    def find_pages():
        doc = pymupdf.open(str(out)); res = {}
        toc_end = 0
        for i, pgx in enumerate(doc):
            if 'Daftar Isi' in pgx.get_text()[:40]: toc_start = i
        # find first page after TOC pages: page whose text starts with 'Kata Pengantar'
        def has(i, d):
            t = doc[i].get_text()
            if d.startswith('Bab '): return re.sub(r'\s+', ' ', t).find(d) >= 0
            return re.search(r'^\s*'+re.escape(d)+r'\s*$', t, re.M)
        start = next(i for i in range(1, len(doc)) if has(i, 'Kata Pengantar') and not has(i, 'Daftar Isi'))
        for k, d in heads:
            for i in range(start, len(doc)):
                if has(i, d): res[d] = i + 1; break
        return res
    pages = find_pages(); render(pages)
    assert find_pages() == pages, 'TOC pages shifted'
    return pages

# ================= DOCX =================
def build_docx():
    from docx import Document
    from docx.shared import Pt, Cm, RGBColor, Emu
    from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
    from docx.enum.table import WD_TABLE_ALIGNMENT
    from docx.enum.section import WD_SECTION
    from docx.oxml.ns import qn
    from docx.oxml import OxmlElement
    hexc = lambda h: RGBColor.from_string(h.strip('#').upper())
    d = Document()
    st = d.styles
    st['Normal'].font.name = 'Calibri'; st['Normal'].font.size = Pt(11)
    st['Normal'].element.rPr.rFonts.set(qn('w:eastAsia'), 'Calibri')
    st['Normal'].paragraph_format.space_after = Pt(6); st['Normal'].paragraph_format.line_spacing = 1.25
    for n, sz, col in (('Heading 1', 22, G), ('Heading 2', 14, B)):
        s = st[n]; s.font.name = 'Calibri'; s.font.size = Pt(sz); s.font.bold = True; s.font.color.rgb = hexc(col)
        s.element.rPr.rFonts.set(qn('w:ascii'), 'Calibri'); s.element.rPr.rFonts.set(qn('w:hAnsi'), 'Calibri')
        s.paragraph_format.space_before = Pt(18 if n == 'Heading 1' else 12); s.paragraph_format.space_after = Pt(8)
        s.paragraph_format.keep_with_next = True
    sec = d.sections[0]
    sec.page_width, sec.page_height = Cm(21), Cm(29.7)
    sec.left_margin = sec.right_margin = Cm(2.2); sec.top_margin = Cm(2.4); sec.bottom_margin = Cm(2.2)
    CW = 21 - 4.4  # content width cm

    PPR_AFTER = ('w:tabs','w:suppressAutoHyphens','w:kinsoku','w:wordWrap','w:overflowPunct','w:topLinePunct','w:autoSpaceDE','w:autoSpaceDN','w:bidi','w:adjustRightInd','w:snapToGrid','w:spacing','w:ind','w:contextualSpacing','w:mirrorIndents','w:suppressOverlap','w:jc','w:textDirection','w:textAlignment','w:textboxTightWrap','w:outlineLvl','w:divId','w:cnfStyle','w:rPr','w:sectPr','w:pPrChange')
    def ins(parent, el, after):
        parent.insert_element_before(el, *after)
    def shade(cell, color):
        tcPr = cell._tc.get_or_add_tcPr(); sh = OxmlElement('w:shd')
        sh.set(qn('w:val'), 'clear'); sh.set(qn('w:color'), 'auto'); sh.set(qn('w:fill'), color.strip('#')); ins(tcPr, sh, ('w:noWrap','w:tcMar','w:textDirection','w:tcFitText','w:vAlign','w:hideMark'))
    def cell_borders(cell, color='DFE5D0'):
        tcPr = cell._tc.get_or_add_tcPr(); b = OxmlElement('w:tcBorders')
        for e in ('top', 'left', 'bottom', 'right'):
            x = OxmlElement(f'w:{e}'); x.set(qn('w:val'), 'single' if e == 'bottom' else 'nil'); x.set(qn('w:sz'), '4'); x.set(qn('w:color'), color); b.append(x)
        ins(tcPr, b, ('w:shd','w:noWrap','w:tcMar','w:textDirection','w:tcFitText','w:vAlign','w:hideMark'))
    def para_shade(p, fill, left_border=None):
        pPr = p._p.get_or_add_pPr(); sh = OxmlElement('w:shd'); sh.set(qn('w:val'), 'clear'); sh.set(qn('w:fill'), fill.strip('#')); ins(pPr, sh, PPR_AFTER)
        if left_border:
            bd = OxmlElement('w:pBdr'); l = OxmlElement('w:left'); l.set(qn('w:val'), 'single'); l.set(qn('w:sz'), '24'); l.set(qn('w:space'), '6'); l.set(qn('w:color'), left_border.strip('#')); bd.append(l); ins(pPr, bd, ('w:shd',)+PPR_AFTER)
    def field(run, instr):
        for t, txt in (('begin', None), (None, instr), ('end', None)):
            if t:
                e = OxmlElement('w:fldChar'); e.set(qn('w:fldCharType'), t); run._r.append(e)
            else:
                e = OxmlElement('w:instrText'); e.set(qn('xml:space'), 'preserve'); e.text = txt; run._r.append(e)
    def inline(p, tokens, size=None, color=None, bold=False):
        b = i = False
        for t in tokens:
            if t.type == 'text' or t.type == 'code_inline':
                r = p.add_run(t.content); r.bold = b or bold; r.italic = i
                if t.type == 'code_inline': r.font.name = 'Consolas'; r.font.size = Pt(9.5)
                if size and t.type != 'code_inline': r.font.size = Pt(size)
                if color: r.font.color.rgb = color
            elif t.type == 'strong_open': b = True
            elif t.type == 'strong_close': b = False
            elif t.type == 'em_open': i = True
            elif t.type == 'em_close': i = False
            elif t.type in ('softbreak', 'hardbreak'): p.add_run().add_break()
            elif t.type == 'link_open' or t.type == 'link_close': pass
    def render_tokens(toks):
        i = 0; list_stack = []
        while i < len(toks):
            t = toks[i]
            if t.type == 'paragraph_open':
                p = d.add_paragraph(); inline(p, toks[i+1].children); i += 3; continue
            if t.type in ('bullet_list_open', 'ordered_list_open'):
                list_stack.append([t.type, 0]); i += 1; continue
            if t.type in ('bullet_list_close', 'ordered_list_close'):
                list_stack.pop(); i += 1; continue
            if t.type == 'list_item_open':
                typ = list_stack[-1]; typ[1] += 1
                p = d.add_paragraph(); pf = p.paragraph_format
                pf.left_indent = Cm(0.9); pf.first_line_indent = Cm(-0.6); pf.space_after = Pt(3)
                lab = '•\t' if typ[0] == 'bullet_list_open' else f'{typ[1]}.\t'
                pf.tab_stops.add_tab_stop(Cm(0.9))
                r = p.add_run(lab); r.bold = True; r.font.color.rgb = hexc(G)
                # inline of first paragraph in item
                j = i + 1
                while toks[j].type != 'inline': j += 1
                inline(p, toks[j].children)
                i = j + 2; continue
            if t.type == 'blockquote_open':
                j = i + 1; txt = []
                while toks[j].type != 'blockquote_close':
                    if toks[j].type == 'inline': txt.append(toks[j])
                    j += 1
                for tk in txt:
                    p = d.add_paragraph(); para_shade(p, 'FFF8DC', Y); p.paragraph_format.left_indent = Cm(0.3); p.paragraph_format.right_indent = Cm(0.2)
                    p.paragraph_format.space_before = Pt(4); p.paragraph_format.space_after = Pt(8); inline(p, tk.children)
                i = j + 1; continue
            if t.type == 'table_open':
                j = i + 1; rows = []; cur = None; head = False
                while toks[j].type != 'table_close':
                    tt = toks[j]
                    if tt.type == 'tr_open': cur = []
                    elif tt.type == 'tr_close': rows.append(cur)
                    elif tt.type in ('th_open', 'td_open'): cur.append((tt.type == 'th_open', toks[j+1].children))
                    j += 1
                ncol = len(rows[0]); tb = d.add_table(rows=len(rows), cols=ncol); tb.alignment = WD_TABLE_ALIGNMENT.CENTER
                tb.autofit = False
                # width heuristics
                lens = [max(len(''.join(c.content for c in r[k][1])) for r in rows) for k in range(ncol)]
                w = [max(2.2, min(l, 40)) for l in lens]; tot = sum(w); w = [CW * x / tot for x in w]
                for ri, r in enumerate(rows):
                    for ci, (isth, ch) in enumerate(r):
                        c = tb.cell(ri, ci); c.width = Cm(w[ci]); p = c.paragraphs[0]; p.paragraph_format.space_after = Pt(1); p.paragraph_format.line_spacing = 1.1
                        if isth:
                            shade(c, G); inline(p, ch, size=9.5, color=RGBColor(255, 255, 255), bold=True)
                        else:
                            if ri % 2 == 0: shade(c, 'F7F9F1')
                            inline(p, ch, size=9.5); cell_borders(c)
                        tcPr = c._tc.get_or_add_tcPr(); m = OxmlElement('w:tcMar')
                        for e in ('top', 'bottom'): x = OxmlElement(f'w:{e}'); x.set(qn('w:w'), '50'); x.set(qn('w:type'), 'dxa'); m.append(x)
                        for e in ('left', 'right'): x = OxmlElement(f'w:{e}'); x.set(qn('w:w'), '90'); x.set(qn('w:type'), 'dxa'); m.append(x)
                        ins(tcPr, m, ('w:textDirection','w:tcFitText','w:vAlign','w:hideMark'))
                    trPr = tb.rows[ri]._tr.get_or_add_trPr(); cs = OxmlElement('w:cantSplit'); trPr.append(cs)
                    if ri == 0: th = OxmlElement('w:tblHeader'); trPr.append(th)
                d.add_paragraph().paragraph_format.space_after = Pt(2)
                i = j + 1; continue
            i += 1
    def add_pic_row(p, figs):
        n = len(figs); gap = 0.3
        for no, cap, name in figs: pass
    def figure(figs):
        n = len(figs)
        if n == 1:
            no, cap, name = figs[0]
            im = Image.open(SHOTS/f'{name}.jpg'); ratio = im.height / im.width
            w = CW; maxh = 15.5
            if w * ratio > maxh: w = maxh / ratio
            p = d.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.keep_with_next = True; p.paragraph_format.space_after = Pt(2)
            p.add_run().add_picture(str(SHOTS/f'{name}.jpg'), width=Cm(w))
            c = d.add_paragraph(); c.alignment = WD_ALIGN_PARAGRAPH.CENTER; c.paragraph_format.space_after = Pt(10)
            r = c.add_run(f'{no}. '); r.bold = True; r.font.size = Pt(9); r.font.color.rgb = hexc(G)
            r = c.add_run(cap); r.font.size = Pt(9); r.font.color.rgb = RGBColor(0x55, 0x55, 0x55)
        else:
            tb = d.add_table(rows=2, cols=n); tb.alignment = WD_TABLE_ALIGNMENT.CENTER; tb.autofit = False
            cw = CW / n if n > 2 else 5.4
            iw = min(cw - 0.4, 4.9 if n == 3 else 5.2)
            for ci, (no, cap, name) in enumerate(figs):
                a = tb.cell(0, ci); a.width = Cm(CW / n); p = a.paragraphs[0]; p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                p.paragraph_format.keep_with_next = True; p.add_run().add_picture(str(SHOTS/f'{name}.jpg'), width=Cm(iw))
                b = tb.cell(1, ci); b.width = Cm(CW / n); q = b.paragraphs[0]; q.alignment = WD_ALIGN_PARAGRAPH.CENTER
                r = q.add_run(f'{no}. '); r.bold = True; r.font.size = Pt(8.5); r.font.color.rgb = hexc(G)
                r = q.add_run(cap); r.font.size = Pt(8.5); r.font.color.rgb = RGBColor(0x55, 0x55, 0x55)
            trPr = tb.rows[0]._tr.get_or_add_trPr(); trPr.append(OxmlElement('w:cantSplit'))
            d.add_paragraph().paragraph_format.space_after = Pt(4)

    # ---- cover (section 1, no header/footer)
    def cover_fill():
        t = d.add_table(rows=1, cols=1); t.alignment = WD_TABLE_ALIGNMENT.CENTER
        c = t.cell(0, 0); shade(c, G); c.width = Cm(CW)
        tcPr = c._tc.get_or_add_tcPr(); m = OxmlElement('w:tcMar')
        for e, v in (('top', 900), ('bottom', 900), ('left', 700), ('right', 700)):
            x = OxmlElement(f'w:{e}'); x.set(qn('w:w'), str(v)); x.set(qn('w:type'), 'dxa'); m.append(x)
        ins(tcPr, m, ('w:textDirection','w:tcFitText','w:vAlign','w:hideMark'))
        tr = t.rows[0]._tr.get_or_add_trPr(); h = OxmlElement('w:trHeight'); h.set(qn('w:val'), str(int(21.5 * 567))); h.set(qn('w:hRule'), 'atLeast'); tr.append(h)
        p = c.paragraphs[0]; p.add_run().add_picture(str(logo_png), width=Cm(3.6))
        def line(txt, size, bold=False, color='FFFFFF', before=0, after=4, spacing=None):
            q = c.add_paragraph(); q.paragraph_format.space_before = Pt(before); q.paragraph_format.space_after = Pt(after)
            r = q.add_run(txt); r.font.size = Pt(size); r.bold = bold; r.font.color.rgb = hexc(color)
            if spacing:
                sp = OxmlElement('w:spacing'); sp.set(qn('w:val'), str(spacing)); r._r.get_or_add_rPr().insert_element_before(sp, 'w:w','w:kern','w:position','w:sz','w:szCs','w:highlight','w:u','w:effect','w:bdr','w:shd','w:fitText','w:vertAlign','w:rtl','w:cs','w:em','w:lang','w:eastAsianLayout','w:specVanish','w:oMath')
            return q
        line('UNPAM TRIP', 16, True, Y.strip('#'), 24, 14, 120)
        line('MANUAL BOOK', 40, True, 'FFFFFF', 30, 0); line('WEBSITE', 40, True, 'FFFFFF', 0, 0); line('UNPAM TRIP', 40, True, 'FFFFFF', 0, 14)
        line('━━━━━━', 14, True, Y.strip('#'), 0, 10)
        line(SUB, 16, False, 'FFFFFF', 0, 120)
        line(VER, 11, True, Y.strip('#'), 60, 2)
        line('Universitas Pamulang, Tangerang Selatan', 11, False, 'FFFFFF', 0, 2)
        line('Seluruh data adalah data demonstrasi akademik. Pembayaran hanya simulasi.', 10, False, 'EDEFE2', 0, 0)
    cover_fill()
    sec2 = d.add_section(WD_SECTION.NEW_PAGE)
    sec2.header.is_linked_to_previous = False; sec2.footer.is_linked_to_previous = False
    # cover section: blank header/footer already (first section empty)
    hp = sec2.header.paragraphs[0]; hp.text = ''
    r = hp.add_run('Manual Book UNPAM TRIP'); r.bold = True; r.font.size = Pt(9); r.font.color.rgb = hexc(G)
    r = hp.add_run('\tPanduan Penggunaan Website'); r.font.size = Pt(9); r.font.color.rgb = RGBColor(0x77, 0x77, 0x77)
    hp.paragraph_format.tab_stops.add_tab_stop(Cm(CW), alignment=2)
    pPr = hp._p.get_or_add_pPr(); bd = OxmlElement('w:pBdr'); bt = OxmlElement('w:bottom'); bt.set(qn('w:val'), 'single'); bt.set(qn('w:sz'), '6'); bt.set(qn('w:space'), '4'); bt.set(qn('w:color'), 'CFD8BD'); bd.append(bt); ins(pPr, bd, ('w:shd',)+PPR_AFTER)
    fp = sec2.footer.paragraphs[0]; fp.paragraph_format.tab_stops.add_tab_stop(Cm(CW), alignment=2)
    r = fp.add_run('© 2026 UNPAM TRIP · Universitas Pamulang\tHalaman '); r.font.size = Pt(8.5); r.font.color.rgb = RGBColor(0x88, 0x88, 0x88)
    r2 = fp.add_run(); r2.font.size = Pt(9); r2.bold = True; r2.font.color.rgb = hexc(G); field(r2, 'PAGE')
    # restart numbering at 1 for section 2
    pg = OxmlElement('w:pgNumType'); pg.set(qn('w:start'), '1'); sec2._sectPr.insert_element_before(pg, 'w:cols','w:formProt','w:vAlign','w:noEndnote','w:titlePg','w:textDirection','w:bidi','w:rtlGutter','w:docGrid','w:printerSettings')

    # ---- TOC
    th = d.add_paragraph(); th.paragraph_format.space_after = Pt(10)
    rr = th.add_run('Daftar Isi'); rr.bold = True; rr.font.size = Pt(22); rr.font.color.rgb = hexc(G)
    p = d.add_paragraph(); r = p.add_run()
    fc = OxmlElement('w:fldChar'); fc.set(qn('w:fldCharType'), 'begin'); r._r.append(fc)
    it = OxmlElement('w:instrText'); it.set(qn('xml:space'), 'preserve'); it.text = 'TOC \\o "1-2" \\h \\z \\u'; r._r.append(it)
    fs = OxmlElement('w:fldChar'); fs.set(qn('w:fldCharType'), 'separate'); r._r.append(fs)
    first = True
    for k, t in heads:
        q = p if first else d.add_paragraph(); first = False
        q.paragraph_format.left_indent = Cm(0 if k == 'h1' else 0.8); q.paragraph_format.space_after = Pt(2 if k == 'h2' else 3)
        q.paragraph_format.space_before = Pt(6 if k == 'h1' else 0)
        rr = q.add_run(t); rr.bold = (k == 'h1'); rr.font.size = Pt(11 if k == 'h1' else 10)
    last = d.paragraphs[-1].add_run(); fe = OxmlElement('w:fldChar'); fe.set(qn('w:fldCharType'), 'end'); last._r.append(fe)
    # update fields on open
    uf = OxmlElement('w:updateFields'); uf.set(qn('w:val'), 'true'); se = d.settings.element
    anchor = next((c for c in se if c.tag in (qn('w:hdrShapeDefaults'), qn('w:footnotePr'), qn('w:endnotePr'), qn('w:compat'), qn('w:docVars'), qn('w:rsids'))), None)
    if anchor is not None: anchor.addprevious(uf)
    else: se.append(uf)

    for k, data in items:
        if k == 'h1':
            h = d.add_heading(data, 1); h.paragraph_format.page_break_before = True
            pPr = h._p.get_or_add_pPr(); bd = OxmlElement('w:pBdr'); bt = OxmlElement('w:bottom'); bt.set(qn('w:val'), 'single'); bt.set(qn('w:sz'), '18'); bt.set(qn('w:space'), '4'); bt.set(qn('w:color'), Y.strip('#')); bd.append(bt); ins(pPr, bd, ('w:shd',)+PPR_AFTER)
        elif k == 'h2': d.add_heading(data, 2)
        elif k == 'md': render_tokens(md.parse(data))
        else: figure(data)
    d.core_properties.title = TITLE; d.core_properties.author = 'UNPAM TRIP'; d.core_properties.subject = SUB
    d.save(str(DOCS/'MANUAL_BOOK_UNPAM_TRIP.docx'))

if __name__ == '__main__':
    what = sys.argv[1:] or ['md', 'pdf', 'docx']
    if 'md' in what: build_md()
    if 'pdf' in what: print(build_pdf())
    if 'docx' in what: build_docx()
    print('done')
