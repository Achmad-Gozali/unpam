"""Bangun aset produksi dari tools/src -> assets/css/site.<hash>.css, assets/js/site.<hash>.js, assets/js/i18n-en.<hash>.js.
Nama berkas memuat hash isi (8 hex), jadi URL berubah setiap isi berubah dan aman di-cache `immutable`.
Referensi di seluruh *.html (semua folder: pages/, trips/, ... lihat routes.html_files) ikut ditulis ulang. Butuh Node.js (esbuild lewat npx).
Jalankan:  python tools/bundle.py"""
import subprocess, pathlib, hashlib, re, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import routes
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / 'tools' / 'src'
HASHED = re.compile(r'^(site|i18n-en)\.[0-9a-f]{8}\.(css|js)$')


def esbuild(text, loader):
    r = subprocess.run('npx --yes esbuild --minify --legal-comments=none --charset=utf8 --loader=' + loader,
                       input=text.encode('utf8'), capture_output=True, shell=True, check=True)
    return r.stdout.decode('utf8')


def emit(directory, stem, ext, content):
    h = hashlib.sha256(content.encode('utf8')).hexdigest()[:8]
    name = f'{stem}.{h}.{ext}'
    (ROOT / 'assets' / directory / name).write_text(content, encoding='utf8', newline='\n')
    return name


def main():
    # buang bundel lama (hash lama) agar tidak menumpuk
    for d in ('css', 'js'):
        for f in (ROOT / 'assets' / d).iterdir():
            if HASHED.match(f.name) or f.name in ('site.css', 'site.js', 'i18n-en.js'): f.unlink()
    read = lambda sub, n: (SRC / sub / n).read_text(encoding='utf8')
    css = emit('css', 'site', 'css', ''.join(esbuild(read('css', f'{n}.css'), 'css') for n in ['fonts', 'fa', 'base', 'app']))
    # kamus EN dimuat dinamis oleh i18n.js: hash-nya harus masuk ke site.js
    en = emit('js', 'i18n-en', 'js', esbuild(read('js', 'i18n-en.js'), 'js'))
    i18n = read('js', 'i18n.js')
    assert "assets/js/i18n-en.js" in i18n
    sources = {n: read('js', f'{n}.js') for n in ['ui', 'app', 'hero-tint', 'pages', 'search']}
    sources['i18n'] = i18n.replace('assets/js/i18n-en.js', 'assets/js/' + en)
    js = emit('js', 'site', 'js', ';\n'.join(esbuild(sources[n], 'js').strip() for n in ['ui', 'app', 'hero-tint', 'pages', 'search', 'i18n']) + '\n')
    # tulis ulang referensi di HTML
    n = 0
    for f in (str(ROOT / r) for r in routes.html_files()):
        t = o = open(f, encoding='utf8', newline='').read()
        t = re.sub(r'/?assets/css/site(?:\.[0-9a-f]{8})?\.css', '/assets/css/' + css, t)
        t = re.sub(r'/?assets/js/site(?:\.[0-9a-f]{8})?\.js', '/assets/js/' + js, t)
        if t != o: open(f, 'w', encoding='utf8', newline='').write(t); n += 1
    print(css, js, en, '| HTML diperbarui:', n)


if __name__ == '__main__':
    main()
