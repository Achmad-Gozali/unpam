# Panduan UNPAM TRIP

## Alur kerja halaman
Halaman HTML dibuat oleh `tools/build_site.py` dari website referensi (Laravel), lalu dipakai sebagai file statis.
Letak berkas dan URL publik ditentukan satu tempat: `tools/routes.py` (folder `pages/`, `trips/`, `bookings/`, `destinations/`, `articles/`; URL bersih tanpa `.html`).
Untuk mengubah **teks/markup** satu halaman cukup edit file `.html`-nya (tautan internal memakai URL bersih root-absolut, mis. `/trips/bromo-sunrise-escape`, aset `/assets/...`). Untuk mengubah data massal (paket, destinasi),
jalankan ulang generator terhadap website referensi:

```
REF_URL=http://127.0.0.1:8001 python tools/build_site.py
```
(`tools/data.json` berisi data paket & destinasi; `REF_URL` adalah alamat website referensi yang berjalan.)

## Seleksi 15 paket
Dari 42 paket dipilih 15 berkonten lengkap dan beragam wilayah/kategori: Bromo, Ijen, Karimunjawa, Nusa Penida,
Labuan Bajo, Raja Ampat, Danau Toba, Sumba, Lombok, Wakatobi, Derawan, Baduy, Tana Toraja, Sabang, Yogyakarta.
Destinasi tanpa paket dihapus (13 tersisa).

## Peta kode
| Berkas | Tanggung jawab |
|---|---|
| `tools/src/css/base.css` | Reset, grid (`container`/`row`/`col-*`), utilitas, formulir, navbar, accordion, offcanvas |
| `tools/src/css/app.css` | Gaya situs (warna, kartu, hero, detail, booking, dll.) — token warna di `:root` |
| `tools/src/js/ui.js` | Komponen UI dasar + helper terjemahan `T()` |
| `tools/src/js/app.js` | Hero slider (autoplay 6,5 dtk, crossfade), lightbox, filter destinasi, scroll-spy, WhatsApp link |
| `tools/src/js/pages.js` | Daftar trip (cari/filter/urut/paginasi), booking → checkout → invoice, formulir Private Trip |
| `tools/src/js/i18n.js` | Ganti bahasa ID/EN (kamus `i18n-en.js` dimuat hanya saat EN) |

**Catatan build (optimasi performa):** sumber CSS/JS ada di `tools/src/`. Situs memuat bundel berhash `assets/css/site.<hash>.css`, `assets/js/site.<hash>.js`, dan `assets/js/i18n-en.<hash>.js` (dibuat otomatis).
- Regenerasi penuh (butuh situs referensi): `python tools/build_all.py` — pasca-proses otomatis berjalan di akhir.
- Hanya pasca-proses HTML yang ada: `python tools/build_all.py --post-only` (urutan: `optimize_html` → `fa_subset` → `search_index` → `vercel_config` → `bundle` → `sitemap`; aman dijalankan berulang).
- Uji lokal: `python tools/dev_server.py 5601` lalu `python tools/qa_playwright.py http://127.0.0.1:5601` (semua halaman, redirect 301, alur booking → invoice).
- Varian gambar mobile: `python tools/make_variants.py`.
- `vercel.json` dihasilkan `tools/vercel_config.py` (jangan diedit manual): redirect 301 URL lama → URL baru (query terbawa), rewrite URL bersih → berkas, dan cache: HTML selalu revalidate; bundel berhash `immutable`; gambar dan font cache 1 hari + stale-while-revalidate (nama berkas tidak berhash).

## Penyimpanan data pengunjung (localStorage)
`ut_bookings` (pesanan), `ut_seats` (kuota terpakai), `ut_inquiries` (Private Trip), `ut_lang` (bahasa).
Pembayaran hanyalah simulasi.
