"""Buat varian gambar kecil untuk mobile (idempoten; dijalankan manual bila gambar sumber berubah):
 - assets/images/hero/{detail,home,listing}-sm.webp : 800 px, untuk banner halaman di layar <768 px (banner tertutup overlay gelap)
 - assets/images/trips/bromo/1-md.webp : 960 px, untuk slide hero pertama beranda via srcset
Jalankan dari root project:  python tools/make_variants.py"""
import pathlib
from PIL import Image
ROOT = pathlib.Path(__file__).resolve().parent.parent / 'assets' / 'images'
JOBS = [(f'hero/{n}.webp', f'hero/{n}-sm.webp', 800, 50) for n in ('detail', 'home', 'listing')] + [('trips/bromo/1.webp', 'trips/bromo/1-md.webp', 960, 72)]
for src, dst, w, q in JOBS:
    im = Image.open(ROOT / src)
    r = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    r.save(ROOT / dst, 'WEBP', quality=q, method=6)
    print(dst, (ROOT / dst).stat().st_size // 1024, 'KB')
