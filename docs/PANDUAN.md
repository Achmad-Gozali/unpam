# Panduan UNPAM TRIP

## Alur kerja halaman
Halaman HTML dibuat oleh `tools/build_site.py` dari website referensi (Laravel), lalu dipakai sebagai file statis.
Untuk mengubah **teks/markup** satu halaman cukup edit file `.html`-nya. Untuk mengubah data massal (paket, destinasi),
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
| `assets/css/base.css` | Reset, grid (`container`/`row`/`col-*`), utilitas, formulir, navbar, accordion, offcanvas |
| `assets/css/app.css` | Gaya situs (warna, kartu, hero, detail, booking, dll.) — token warna di `:root` |
| `assets/js/ui.js` | Komponen UI dasar + helper terjemahan `T()` |
| `assets/js/app.js` | Hero slider (autoplay 6,5 dtk, crossfade), lightbox, filter destinasi, scroll-spy, WhatsApp link |
| `assets/js/pages.js` | Daftar trip (cari/filter/urut/paginasi), booking → checkout → invoice, formulir Private Trip |
| `assets/js/i18n.js` | Ganti bahasa ID/EN (kamus `i18n-en.js` dimuat hanya saat EN) |

## Penyimpanan data pengunjung (localStorage)
`ut_bookings` (pesanan), `ut_seats` (kuota terpakai), `ut_inquiries` (Private Trip), `ut_lang` (bahasa).
Pembayaran hanyalah simulasi.
