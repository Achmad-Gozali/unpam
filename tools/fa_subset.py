"""Pangkas Font Awesome ke ikon yang benar-benar dipakai (HTML + JS + CSS).
Input : tools/src/css/fa-full.css, tools/src/fonts/fa-*.woff2 (versi lengkap)
Output: tools/src/css/fa.css, assets/fonts/fa-*.woff2 (subset)
Jalankan dari root project:  python tools/fa_subset.py  (butuh fonttools: pip install fonttools brotli)"""
import re, glob, subprocess, os, sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'tools'))
import routes


def main():
    os.chdir(ROOT)
    used = set()
    for f in routes.html_files() + glob.glob('tools/src/js/*.js') + glob.glob('tools/src/css/app.css') + glob.glob('tools/src/css/base.css'):
        used |= set(re.findall(r'fa-[a-z0-9]+(?:-[a-z0-9]+)*', open(f, encoding='utf8').read()))
    css = open('tools/src/css/fa-full.css', encoding='utf8').read()
    BS = chr(92); cps = []
    def keep(m):
        names = [s for s in m.group(1).split(',') if s[1:] in used]
        if not names: return ''
        cps.append(m.group(2).split()[0].lstrip(BS))
        return ','.join(names) + '{--fa:"' + m.group(2) + '"}'
    new = re.sub(r'((?:\.fa-[a-z0-9-]+,?)+)\{--fa:"(' + BS + BS + r'[0-9a-f]+ ?)"\}', keep, css)
    open('tools/src/css/fa.css', 'w', encoding='utf8').write(new)
    uni = ','.join('U+' + c for c in sorted(set(cps)))
    for n in ['solid-900', 'regular-400', 'brands-400']:
        subprocess.run(['pyftsubset', f'tools/src/fonts/fa-{n}.woff2', '--unicodes=' + uni, '--flavor=woff2', '--layout-features=',
                        '--no-hinting', '--desubroutinize', f'--output-file=assets/fonts/fa-{n}.woff2'], check=True)
    print(len(cps), 'ikon dipertahankan')


if __name__ == '__main__':
    main()
