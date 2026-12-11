# UNPAM TRIP

Website publik open trip dengan **HTML5 + CSS3 + JavaScript Vanilla** (tanpa framework), mereplikasi website referensi
`PROJECT-TRIP`. Halaman Admin dan Dashboard Pengguna sengaja tidak dibuat. Berisi 15 paket Open Trip dan 13 destinasi.
Seluruh data (harga, jadwal, rating, ulasan) adalah data demonstrasi akademik; pembayaran hanya simulasi.

## Menjalankan
Situs memakai **URL bersih** (tanpa `.html`) dan tautan root-absolut (`/assets/...`), jadi tidak bisa dibuka lewat `file://`.
Jalankan server lokal yang meniru aturan `vercel.json` (redirect 301 + rewrite):

```
python tools/dev_server.py        # http://127.0.0.1:5500
```

## Struktur folder
```
/                       halaman inti (URL tetap di root)
├── index.html          /
├── open-trip.html      /open-trip          (daftar 15 paket: cari, filter, urut, paginasi)
├── checkout.html       /checkout?code=...  (pembayaran simulasi)
├── invoice.html        /invoice?code=...
├── 404.html
├── pages/              halaman informasi & kebijakan
├── trips/              15 detail paket        /trips/<paket>
├── bookings/           15 formulir pemesanan  /bookings/<paket>
├── destinations/       daftar + 13 destinasi  /destinations, /destinations/<destinasi>
├── articles/           daftar + 8 artikel     /articles, /articles/<artikel>
├── assets/
│   ├── css/            site.<hash>.css (bundel)
│   ├── js/             site.<hash>.js, i18n-en.<hash>.js (bundel)
│   ├── images/         hero/ logo/ flags/ trips/ wisata/ wisata-hero/ kuliner/
│   └── fonts/          Plus Jakarta Sans, Font Awesome (subset)
├── docs/               Manual Book, Panduan Presentasi, PANDUAN.md, migration/ (peta URL lama -> baru)
├── tools/              generator, data, optimasi & pipeline build (lihat di bawah)
└── vercel.json         redirect 301 URL lama, rewrite URL bersih, header cache (dihasilkan otomatis)
```

## URL
| Halaman | URL baru | Berkas |
|---|---|---|
| Beranda | `/` | `index.html` |
| Open Trip | `/open-trip` | `open-trip.html` |
| Detail paket | `/trips/bromo-sunrise-escape` | `trips/bromo-sunrise-escape.html` |
| Pemesanan | `/bookings/bromo-sunrise-escape` | `bookings/bromo-sunrise-escape.html` |
| Pembayaran / Invoice | `/checkout?code=UT-...` , `/invoice?code=UT-...` | `checkout.html`, `invoice.html` |
| Destinasi | `/destinations`, `/destinations/gunung-bromo` | `destinations/*.html` |
| Artikel | `/articles`, `/articles/panduan-liburan-labuan-bajo` | `articles/*.html` |
| Tentang / Kontak | `/about`, `/contact` | `pages/about.html`, `pages/contact.html` |
| Private Trip | `/private-trip` | `pages/private-trip.html` |
| Wisata Indonesia | `/explore-indonesia` | `pages/explore-indonesia.html` |
| Kebijakan | `/privacy-policy`, `/terms`, `/refund-policy` | `pages/*.html` |

Semua URL lama (`/trip-bromo-sunrise-escape-2h1m.html`, `/destinasi-gunung-bromo.html`, `/tentang-kami.html`, dst.)
dialihkan **301** ke URL baru dengan query string (`?code=`, `?q=`, ...) tetap terbawa. Daftar lengkap: `docs/migration/URL_LAMA_KE_BARU.md`.
Sumber tunggal struktur & URL: `tools/routes.py`.

## Alat (tools/)
| Berkas | Fungsi |
|---|---|
| `routes.py` | Peta berkas <-> URL (dipakai semua alat lain) |
| `build_all.py` | Pipeline: `optimize_html` -> `fa_subset` -> `search_index` -> `vercel_config` -> `bundle` -> `sitemap` (`--post-only` bila tanpa situs referensi) |
| `build_site.py` | Generator HTML dari situs referensi (butuh server referensi) |
| `vercel_config.py` | Menghasilkan `vercel.json` dari `routes.py` |
| `search_index.py` | Indeks autocomplete pencarian beranda |
| `sitemap.py` | `sitemap.xml` + `robots.txt` (butuh alamat domain: `SITE_URL=https://... python tools/sitemap.py`) |
| `dev_server.py` | Server lokal yang meniru `vercel.json` |
| `qa_playwright.py` | Uji otomatis seluruh halaman, redirect, dan alur booking |
| `migrate_structure.py` | Migrasi satu kali dari struktur datar (arsip) |

Dokumentasi lebih rinci: `docs/PANDUAN.md`.
