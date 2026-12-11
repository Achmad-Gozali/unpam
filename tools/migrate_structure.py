"""Migrasi SATU KALI: struktur datar (70 .html di root) -> struktur folder + URL bersih.
Memindahkan berkas dengan `git mv` (riwayat terjaga), menulis ulang semua tautan (halaman -> URL bersih,
aset -> /assets/...), dan menghapus 5 halaman pengalihan lama (diganti redirect 301 di vercel.json).
Tidak perlu dijalankan lagi; disimpan sebagai dokumentasi migrasi. Gunakan: python tools/migrate_structure.py"""
import os, re, subprocess, sys, io
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import routes

ROOT = routes.ROOT


def git(*a): subprocess.run(['git', *a], cwd=ROOT, check=True)


def main():
    rs = routes.routes()
    mapping = {r['old']: r for r in rs}
    # 1) catat URL lama + pemetaan
    lines = ['# Daftar URL lama -> URL baru (dibuat otomatis oleh tools/migrate_structure.py)', '', '| URL lama | URL baru | Berkas baru |', '|---|---|---|']
    for r in rs:
        lines.append(f"| /{r['old']} | {r['url'] or '(404 otomatis)'} | {r['file']} |")
    for o, u in routes.LEGACY_REDIRECTS.items():
        lines.append(f'| /{o} | {u} | (berkas pengalihan dihapus, diganti redirect 301) |')
    os.makedirs(os.path.join(ROOT, 'docs', 'migration'), exist_ok=True)
    io.open(os.path.join(ROOT, 'docs', 'migration', 'URL_LAMA_KE_BARU.md'), 'w', encoding='utf8', newline='\n').write('\n'.join(lines) + '\n')
    # 2) pindahkan berkas
    for r in rs:
        if r['old'] == r['file']: continue
        os.makedirs(os.path.dirname(os.path.join(ROOT, r['file'])) or ROOT, exist_ok=True)
        git('mv', r['old'], r['file'])
    for o in routes.LEGACY_REDIRECTS: git('rm', '-q', o)
    # 3) tulis ulang tautan
    names = sorted([r['old'] for r in rs if r['url']] + list(routes.LEGACY_REDIRECTS), key=len, reverse=True)
    urlmap = {r['old']: r['url'] for r in rs if r['url']}
    urlmap.update(routes.LEGACY_REDIRECTS)
    pat = re.compile(r'(?<![A-Za-z0-9_\-./])(' + '|'.join(re.escape(n) for n in names) + r')(?![A-Za-z0-9_\-.])')
    n_files = 0
    for rel in routes.html_files():
        p = os.path.join(ROOT, rel)
        t = o = io.open(p, encoding='utf8', newline='').read()
        t = pat.sub(lambda m: urlmap[m.group(1)], t)
        t = re.sub(r'(["\'(=,\s])assets/', r'\1/assets/', t)
        if t != o: io.open(p, 'w', encoding='utf8', newline='').write(t); n_files += 1
    print('berkas ditulis ulang:', n_files)


if __name__ == '__main__':
    main()
