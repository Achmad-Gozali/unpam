# UNPAM TRIP

Website publik open trip dengan **HTML5 + CSS3 + JavaScript Vanilla** (tanpa framework), mereplikasi website referensi
`PROJECT-TRIP`. Halaman Admin dan Dashboard Pengguna sengaja tidak dibuat. Berisi 15 paket Open Trip dan 13 destinasi.

## Menjalankan
Buka `index.html`, atau jalankan server statis di folder ini:
`python -m http.server 5500` lalu buka `http://localhost:5500`.

## Struktur folder
```
/                     70 halaman HTML (semua di root agar URL tetap sama)
├── assets/
│   ├── css/          fonts.css · fa.css (ikon) · base.css (reset, grid, utilitas) · app.css (gaya situs)
│   ├── js/           ui.js (navbar, collapse, dropdown, offcanvas, helper T)
│   │                 app.js (hero slider, lightbox, filter destinasi, tab detail, reveal)
│   │                 hero-tint.js (overlay hero) · pages.js (daftar trip, booking, checkout, invoice, private trip)
│   │                 i18n.js + i18n-en.js (pengalih bahasa ID/EN)
│   ├── fonts/        Plus Jakarta Sans, Font Awesome (woff2)
│   └── images/       hero/ logo/ flags/ trips/ wisata/ wisata-hero/ kuliner/
├── docs/             Manual_Book_UNPAM_TRIP.pdf · PANDUAN.md
└── tools/            build_site.py (generator halaman) · data.json (data 15 paket + 13 destinasi)
```

## Halaman
| Berkas | Isi |
|---|---|
| `index.html` | Beranda |
| `open-trip.html` | Daftar 15 paket: cari, filter, urut, paginasi |
| `trip-<slug>.html` | Detail paket (15) |
| `booking-<slug>.html` → `checkout.html` → `invoice.html` | Alur pemesanan (simulasi, tersimpan di localStorage) |
| `destinasi.html`, `destinasi-<slug>.html` | 13 destinasi + filter provinsi |
| `wisata-indonesia.html`, `private-trip.html`, `tentang-kami.html`, `kontak-kami.html` | Halaman informasi + formulir |
| `artikel.html`, `artikel-<slug>.html` | Artikel (8) |
| `kebijakan-privasi.html`, `syarat-ketentuan.html`, `kebijakan-pengembalian-dana.html` | Legal |
| `404.html` | Halaman tidak ditemukan |
| `paket.html`, `detail.html`, `pesan.html`, `tentang.html`, `kontak.html` | Pengalihan dari URL versi lama |

Dokumentasi lebih rinci: `docs/PANDUAN.md`.
