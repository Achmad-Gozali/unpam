# Kata Pengantar

Puji syukur kami panjatkan ke hadirat Tuhan Yang Maha Esa. Manual Book ini disusun sebagai panduan bagi pengunjung yang ingin memanfaatkan website **UNPAM TRIP**, layanan *open trip* karya mahasiswa Universitas Pamulang, Tangerang Selatan.

Dokumen ini menjelaskan cara menggunakan seluruh fitur publik website: menjelajah halaman, mencari dan menyaring paket Open Trip, membaca detail paket dan destinasi, melakukan pemesanan, menyelesaikan checkout dan pembayaran simulasi, membuka invoice, menghubungi tim UNPAM TRIP, mengajukan Private Trip, mengganti bahasa, hingga menggunakan website dari smartphone.

Seluruh tangkapan layar (screenshot) dalam dokumen ini diambil langsung dari website UNPAM TRIP yang berjalan. Isi dokumen mengikuti implementasi website terbaru dan menggantikan Manual Book versi sebelumnya yang berfokus pada struktur kode. Dokumen ini tidak membahas halaman admin maupun dashboard pengguna karena fitur tersebut memang tidak tersedia di website.

> **Penting:** Seluruh harga, jadwal, rating, ulasan, dan pembayaran di website UNPAM TRIP adalah **data demonstrasi akademik**. Pembayaran berjalan sebagai **simulasi**, bukan transaksi sungguhan dan bukan transaksi produksi melalui Midtrans.

Kami berharap manual ini membantu Anda menggunakan website dengan mudah. Kritik dan saran dapat disampaikan melalui halaman Kontak Kami.

Tangerang Selatan, Desember 2026

Tim UNPAM TRIP

# Bab 1. Pengenalan Website

## 1.1 Tentang UNPAM TRIP

UNPAM TRIP adalah website layanan *open trip* yang dikembangkan sebagai proyek mahasiswa Universitas Pamulang, Tangerang Selatan. Website ini memudahkan pengunjung memilih paket perjalanan kelompok ke berbagai destinasi di Indonesia: memilih paket, memilih tanggal keberangkatan, mengisi data, lalu menyelesaikan pembayaran.

## 1.2 Tujuan Penggunaan

Dengan website ini Anda dapat:

- melihat **15 paket Open Trip** beserta harga, durasi, jadwal, dan sisa kuota;
- mengenal **13 destinasi** di 13 provinsi beserta cerita, objek wisata, kuliner, dan tips perjalanan;
- membandingkan paket dengan pencarian, filter, dan pengurutan;
- memesan paket **tanpa perlu membuat akun atau login**;
- mengikuti alur checkout, pembayaran simulasi, dan melihat invoice;
- mengajukan **Private Trip** untuk rombongan sendiri;
- menghubungi tim UNPAM TRIP melalui WhatsApp, email, atau formulir;
- membaca website dalam **Bahasa Indonesia** atau **Bahasa Inggris**.

## 1.3 Fitur yang Tersedia

| Fitur | Keterangan |
|---|---|
| Beranda | Hero destinasi, formulir pencarian cepat, rekomendasi trip, artikel |
| Open Trip | Daftar 15 paket dengan pencarian, filter, pengurutan, dan paginasi |
| Detail Paket | Galeri foto, deskripsi, itinerary, fasilitas, lokasi, FAQ, ulasan |
| Destinasi | 13 destinasi dengan pencarian dan filter provinsi |
| Pemesanan | Formulir tiga bagian: jadwal, data pemesan, data peserta |
| Checkout | Pilihan metode pembayaran simulasi dan hitung mundur 12 jam |
| Invoice | Rincian pesanan, status, dan tombol cetak / simpan PDF |
| Private Trip | Formulir permintaan penawaran rombongan |
| Kontak Kami | Formulir yang diteruskan ke WhatsApp, email, dan alamat |
| Bahasa | Pengalih Indonesia (ID) dan Inggris (EN) |
| Tampilan responsif | Desktop, tablet, dan smartphone |

## 1.4 Daftar 15 Paket Open Trip

| No | Paket | Provinsi | Kategori | Durasi | Harga mulai / orang |
|---|---|---|---|---|---|
| 1 | Bromo Sunrise Escape | Jawa Timur | Wisata Alam | 2 hari 1 malam | Rp 899.000 |
| 2 | Ijen Blue Fire Trek | Jawa Timur | Petualangan | 2 hari 1 malam | Rp 975.000 |
| 3 | Karimunjawa Island Hopping | Jawa Tengah | Wisata Bahari | 3 hari 2 malam | Rp 1.590.000 |
| 4 | Nusa Penida Cliff & Coast | Bali | Pulau & Pantai | 3 hari 2 malam | Rp 1.450.000 |
| 5 | Labuan Bajo Komodo Voyage | Nusa Tenggara Timur | Wisata Bahari | 3 hari 2 malam | Rp 2.790.000 |
| 6 | Raja Ampat Wayag & Piaynemo | Papua Barat Daya | Wisata Bahari | 5 hari 4 malam | Rp 6.990.000 |
| 7 | Danau Toba Samosir Heritage | Sumatera Utara | Budaya & Sejarah | 3 hari 2 malam | Rp 1.550.000 |
| 8 | Sumba Savana & Weekuri | Nusa Tenggara Timur | Wisata Alam | 4 hari 3 malam | Rp 3.290.000 |
| 9 | Lombok & Tiga Gili Getaway | Nusa Tenggara Barat | Pulau & Pantai | 3 hari 2 malam | Rp 1.390.000 |
| 10 | Wakatobi Reef & Hoga | Sulawesi Tenggara | Wisata Bahari | 4 hari 3 malam | Rp 3.790.000 |
| 11 | Baduy Dalam Cultural Trekking | Banten | Budaya & Sejarah | 2 hari 1 malam | Rp 599.000 |
| 12 | Derawan & Maratua Jellyfish Escape | Kalimantan Timur | Wisata Bahari | 4 hari 3 malam | Rp 3.990.000 |
| 13 | Tana Toraja Tongkonan Journey | Sulawesi Selatan | Budaya & Sejarah | 3 hari 2 malam | Rp 1.990.000 |
| 14 | Sabang Pulau Weh Explorer | Aceh | Pulau & Pantai | 3 hari 2 malam | Rp 1.690.000 |
| 15 | Yogyakarta Borobudur & Merapi | DI Yogyakarta | Budaya & Sejarah | 3 hari 2 malam | Rp 949.000 |

Harga di atas adalah harga promo yang tampil di website pada saat dokumen ini disusun dan dapat berubah mengikuti data website.

## 1.5 Hal yang Perlu Diketahui

> **Pembayaran adalah simulasi.** Website tidak memproses uang sungguhan dan tidak menyimpan data kartu. Tampilan pembayaran dibuat untuk mendemonstrasikan alur checkout; ini bukan transaksi produksi Midtrans. Beberapa teks di halaman memakai istilah *sandbox*; maknanya sama: data uji tanpa uang sungguhan.

- **Tanpa login.** Tidak ada halaman akun, dashboard pengguna, maupun halaman admin.
- **Data tersimpan di browser.** Pesanan, invoice, dan pilihan bahasa disimpan di penyimpanan lokal (*local storage*) browser yang Anda gunakan, bukan di server. Gunakan browser dan perangkat yang sama untuk membuka kembali invoice.
- **Kuota bersifat simulasi.** Sisa kursi dikurangi berdasarkan pesanan yang dibuat di browser Anda.
- **Data demonstrasi.** Harga, jadwal, rating, dan ulasan bukan penawaran komersial sungguhan.

# Bab 2. Persyaratan Perangkat dan Browser

## 2.1 Perangkat

| Perangkat | Keterangan |
|---|---|
| Komputer / laptop | Layar desktop; tata letak penuh dengan filter di sisi kiri |
| Tablet | Tata letak menyesuaikan lebar layar |
| Smartphone | Menu menjadi tombol ikon (hamburger), filter tampil sebagai panel geser |

## 2.2 Browser

Gunakan browser modern versi terbaru, seperti Google Chrome, Microsoft Edge, Mozilla Firefox, atau Safari. Tampilan dalam manual ini diambil menggunakan Google Chrome (mesin Chromium).

## 2.3 Persyaratan Lain

- **Koneksi internet** untuk memuat halaman, gambar, dan peta lokasi.
- **JavaScript aktif.** Pencarian, filter, pemesanan, checkout, invoice, dan pengalih bahasa membutuhkan JavaScript.
- **Penyimpanan lokal (local storage) aktif.** Tanpa ini pesanan tidak dapat disimpan dan invoice tidak dapat ditampilkan. Mode penyamaran (*incognito*) menghapus data ini saat jendela ditutup.
- **Aplikasi WhatsApp atau WhatsApp Web** bila Anda ingin menghubungi tim melalui tombol WhatsApp.

# Bab 3. Panduan Navigasi Halaman

## 3.1 Bilah Navigasi (Navbar)

Bilah navigasi tampil di bagian atas setiap halaman dan berisi:

1. **Logo UNPAM TRIP**: klik untuk kembali ke Beranda.
2. **Menu utama**: Beranda, Open Trip, Jelajahi, Tentang Kami, dan Kontak.
3. **Pengalih bahasa**: tombol ID dan EN.

![Bilah navigasi pada halaman Beranda: logo (1) dan menu utama serta pengalih bahasa (2)](d01-beranda-hero)

Menu **Jelajahi** membuka daftar turun yang berisi **Destinasi**, **Wisata Indonesia**, dan **Private Trip**.

![Menu Jelajahi: tombol menu (1) dan daftar halaman yang terbuka (2)](d04-menu-jelajahi)

## 3.2 Daftar Halaman Website

| Halaman | Fungsi |
|---|---|
| **Beranda** | Halaman utama: hero destinasi, pencarian cepat, rekomendasi trip, artikel |
| **Open Trip** | Daftar seluruh paket dengan pencarian, filter, dan pengurutan |
| **Detail Paket** | Informasi lengkap satu paket; 15 halaman, satu per paket |
| **Formulir Pemesanan** | Mengisi data pemesanan; 15 halaman, satu per paket |
| **Checkout** | Memilih metode pembayaran simulasi |
| **Invoice** | Rincian pesanan dan status pembayaran |
| **Destinasi** | Daftar 13 destinasi dengan pencarian dan filter provinsi |
| **Detail Destinasi** | Cerita, objek wisata, aktivitas, kuliner, tips; 13 halaman |
| **Wisata Indonesia** | Panduan alam, budaya, dan kuliner Nusantara |
| **Private Trip** | Informasi dan formulir permintaan penawaran rombongan |
| **Tentang Kami** | Profil dan nilai UNPAM TRIP |
| **Kontak Kami** | Formulir pesan, email, telepon, dan alamat |
| **Artikel** | Cerita dan tips perjalanan; satu halaman daftar dan 8 artikel |
| **Kebijakan Privasi, Syarat & Ketentuan, Pengembalian Dana** | Informasi legal |
| **404** | Tampil bila alamat halaman tidak ditemukan |

Website terdiri atas 70 berkas halaman HTML. Lima di antaranya (paket, detail, pesan, tentang, kontak) hanya mengalihkan alamat versi lama ke halaman yang sesuai, sehingga pengunjung tidak perlu menggunakannya secara langsung.

## 3.3 Beranda

Beranda menampilkan hero berisi destinasi unggulan dengan tombol **Lihat Paket** dan **Semua Destinasi**. Lima kartu destinasi di bagian bawah hero dapat diklik untuk mengganti destinasi yang ditampilkan. Gulir ke bawah untuk menemukan formulir pencarian cepat, daftar destinasi per provinsi, trip pilihan editor, trip paling banyak diulas, provinsi trending, alasan memilih UNPAM TRIP, dan artikel.

![Formulir pencarian cepat di Beranda (1)](d02-beranda-cari)

Pada formulir pencarian cepat isi **Mau ke mana?** (nama trip, destinasi, atau provinsi), pilih **Mulai tanggal** bila perlu, lalu klik **Cari Trip**. Anda akan dibawa ke halaman Open Trip dengan hasil yang sudah tersaring.

## 3.4 Tombol WhatsApp dan Footer

Tombol hijau WhatsApp mengambang di pojok kanan bawah setiap halaman. Footer berisi tautan cepat (Jelajahi, Bantuan, Kebijakan) dan kontak UNPAM TRIP.

![Footer website berisi tautan cepat dan kontak](d56-footer)

## 3.5 Halaman Informasi Lain

![Halaman Tentang Kami](d50-tentang)

![Halaman Wisata Indonesia](d51-wisata)

![Halaman daftar Artikel](d52-artikel)

Halaman **Artikel** memuat bacaan seperti panduan menjelajahi Bromo, tips open trip, dan panduan packing. Klik kartu artikel untuk membaca selengkapnya. Bila alamat yang Anda buka tidak ada, website menampilkan halaman 404 dengan tautan kembali.

![Halaman 404 saat alamat tidak ditemukan](d55-404)

# Bab 4. Mencari, Memilih, dan Membaca Detail Paket

## 4.1 Membuka Halaman Open Trip

Klik **Open Trip** pada menu utama, atau tombol **Lihat Paket** di Beranda. Halaman ini berisi filter di sisi kiri, kotak pencarian dan pengurutan di bagian atas, serta daftar kartu paket.

![Halaman Open Trip: panel filter (1), kotak pencarian (2), pengurutan (3), kartu paket (4)](d05-open-trip)

## 4.2 Membaca Kartu Paket

Setiap kartu paket menampilkan: label **Hemat (persen)**, kategori, lokasi, nama paket, rating dan jumlah ulasan, ringkasan, **durasi**, tanggal **berangkat** terdekat beserta jumlah jadwal lain, **sisa kuota**, harga promo, harga coret, dan tombol **Lihat Detail**. Klik kartu untuk membuka detail paket.

## 4.3 Mencari Paket

Ketik kata kunci pada kotak pencarian (nama trip, destinasi, atau provinsi), lalu tekan **Enter** atau klik **Cari**. Jumlah hasil ditampilkan di bawah kotak pencarian.

![Hasil pencarian "bromo": kotak pencarian (1) dan jumlah hasil (2)](d07-open-trip-cari)

Bila tidak ada paket yang cocok, website menampilkan pesan **Belum ada trip yang cocok**. Ubah kata kunci atau klik **Atur ulang filter**.

![Tampilan saat tidak ada hasil](d11-open-trip-kosong)

## 4.4 Menyaring Paket dengan Filter

Panel filter menyediakan pilihan berikut:

| Filter | Pilihan |
|---|---|
| Kategori | Wisata Alam, Petualangan, Wisata Bahari, Budaya & Sejarah, Pulau & Pantai |
| Provinsi | 13 provinsi tujuan |
| Durasi | 1 hari, 2 hari, 3 hari, atau 4 hari ke atas |
| Harga per orang | Isi harga minimum dan/atau maksimum, atau geser penggeser harga |
| Berangkat mulai | Tanggal paling awal keberangkatan |

Cara memakai filter:

1. Centang satu atau beberapa pilihan, atau isi harga dan tanggal.
2. Klik **Terapkan**.
3. Untuk menghapus seluruh filter, klik **Atur ulang**.

![Hasil filter kategori Wisata Bahari dengan harga maksimum Rp 2.000.000: jumlah hasil (1)](d09-open-trip-filter)

> **Catatan:** Filter dalam satu kelompok bersifat "atau" (misalnya dua provinsi sekaligus), sedangkan antarkelompok bersifat "dan" (misalnya kategori tertentu *dan* harga di bawah batas). Pilihan filter ikut tersimpan pada alamat halaman, sehingga hasil dapat dibagikan lewat tautan.

## 4.5 Mengurutkan Paket

Pilih urutan pada daftar **Urutkan**: Terpopuler, Harga Terendah, Harga Tertinggi, Terbaru, atau Rating Tertinggi. Daftar langsung menyesuaikan.

![Pengurutan Harga Terendah: pilihan urutan (1) dan paket termurah di posisi pertama (2)](d08-open-trip-urut)

## 4.6 Berpindah Halaman (Paginasi)

Setiap halaman menampilkan paling banyak 9 paket. Dengan 15 paket tersedia, terdapat 2 halaman. Gunakan nomor halaman atau tanda panah di bagian bawah daftar.

![Paginasi di bawah daftar paket (1)](d10b-paginasi)

## 4.7 Membaca Detail Paket

Klik kartu paket untuk membuka halaman detail. Bagian atas berisi nama paket, kategori, lokasi, rating, dan galeri foto.

![Halaman detail paket (hero)](d12b-detail-galeri-tab)

**Galeri foto.** Klik foto atau tombol **Lihat 5 foto** untuk membuka tampilan besar (*lightbox*). Gunakan tanda panah kiri/kanan untuk berganti foto dan tombol **X** untuk menutup.

![Galeri foto dalam tampilan besar](d19-lightbox)

**Tab bagian.** Baris tab (Deskripsi, Itinerary, Fasilitas, Lokasi, FAQ, Ulasan) membawa Anda langsung ke bagian terkait.

**Deskripsi dan highlight.** Menjelaskan isi trip, lama perjalanan, jumlah maksimal peserta, dan titik kumpul. Klik **Selengkapnya** untuk membaca deskripsi penuh. Tautan **Kenali destinasinya** membuka halaman destinasi terkait.

![Deskripsi trip dan kartu pemesanan di sisi kanan (1)](d13-detail-deskripsi)

**Itinerary.** Rencana per hari lengkap dengan jam kegiatan. Klik judul hari untuk membuka atau menutup rinciannya.

![Itinerary per hari](d14-detail-itinerary)

**Fasilitas.** Daftar yang **termasuk** dan **tidak termasuk** dalam paket. **Lokasi** menampilkan alamat titik kumpul dan tombol **Buka di Google Maps**.

![Fasilitas dan lokasi titik kumpul](d15-detail-fasilitas)

**FAQ dan ulasan.** Pertanyaan umum tentang paket dapat dibuka satu per satu. Bagian ulasan menampilkan rating rata-rata dan komentar peserta. Ulasan bersifat data demonstrasi.

![Pertanyaan umum (FAQ)](d16-detail-faq)

![Ulasan peserta](d17-detail-ulasan)

Di bagian bawah halaman terdapat **Trip terkait** untuk membandingkan paket lain.

# Bab 5. Melihat Detail Destinasi

## 5.1 Halaman Daftar Destinasi

Buka **Jelajahi → Destinasi**. Halaman memuat 13 destinasi. Gunakan kotak **Cari destinasi** untuk mencari berdasarkan nama atau lokasi, atau tombol **Pilih Provinsi** untuk menyaring.

![Halaman Destinasi: kotak pencarian (1)](d20-destinasi)

Cara menyaring berdasarkan provinsi:

1. Klik **Pilih Provinsi**.
2. Centang satu atau beberapa provinsi (tersedia kotak pencarian provinsi).
3. Klik **Terapkan**. Provinsi aktif tampil sebagai label **Filter aktif**.
4. Klik **Atur ulang** untuk menampilkan semua destinasi.

## 5.2 Halaman Detail Destinasi

Klik kartu destinasi atau tombol **Jelajahi Destinasi**. Halaman detail berisi: cerita destinasi, daya tarik dan objek wisata, aktivitas yang bisa dilakukan, kuliner khas, tips perjalanan, waktu terbaik berkunjung, serta paket Open Trip yang tersedia untuk destinasi tersebut dan destinasi lainnya.

![Halaman detail destinasi Gunung Bromo](d22-destinasi-detail)

Untuk memesan, pilih paket pada bagian **Paket open trip**, lalu lanjutkan sesuai Bab 6.

# Bab 6. Tutorial Pemesanan Langkah demi Langkah

Pemesanan dilakukan sebagai tamu, **tanpa login**. Contoh dalam bab ini memakai paket *Bromo Sunrise Escape 2H1M* untuk 2 peserta.

## Langkah 1. Pilih Jadwal dan Jumlah Peserta

Buka halaman detail paket. Pada kartu pemesanan di sisi kanan:

1. Pilih salah satu **jadwal** keberangkatan. Setiap jadwal menampilkan tanggal, sisa kursi, dan harga.
2. Pilih **Jumlah peserta**.
3. Klik **Pesan Sekarang**.

![Memilih jadwal dan jumlah peserta pada kartu pemesanan (1)](d3-pilih-jadwal)

> **Catatan:** Jadwal yang kuotanya habis ditandai **Penuh** dan tidak dapat dipilih. Tombol **Tanya via WhatsApp** dapat dipakai bila Anda ingin bertanya lebih dulu.

## Langkah 2. Isi Formulir Pemesanan

Formulir pemesanan terdiri atas tiga bagian. Kolom wajib harus terisi.

**1. Pilih jadwal.** Jadwal dari halaman sebelumnya sudah terpilih; Anda dapat menggantinya.

**2. Data pemesan.**

| Kolom | Aturan |
|---|---|
| Nama lengkap | Wajib diisi |
| Email | Wajib, harus berformat email yang benar |
| Nomor WhatsApp | Wajib, 8 sampai 20 karakter (angka, +, -, spasi, tanda kurung) |
| Jumlah peserta | 1 sampai 10; gunakan tombol + dan − |

![Bagian data pemesan: nama (1) dan jumlah peserta (2)](d3-form-data)

**3. Data peserta.** Akan muncul satu baris untuk setiap peserta: **nama** (wajib), **jenis kelamin** (Laki-laki atau Perempuan), dan **nomor identitas** (opsional). Anda juga dapat mengisi **Catatan** (misalnya alergi makanan atau permintaan khusus).

![Formulir yang sudah terisi](d3-form-terisi)

Di bagian bawah, centang pernyataan setuju terhadap syarat dan ketentuan serta pemahaman bahwa halaman ini adalah simulasi akademik. Lalu klik **Lanjut ke Pembayaran**.

![Persetujuan (1) dan tombol Lanjut ke Pembayaran (2)](d3-form-bawah)

## Langkah 3. Perbaiki Kesalahan Isian

Bila ada kolom yang belum benar, formulir tidak dilanjutkan dan kotak merah berisi daftar kesalahan ditampilkan, misalnya *Nama lengkap wajib diisi*, *Format email tidak valid*, atau *Kamu perlu menyetujui syarat & ketentuan*. Kolom yang bermasalah ditandai merah. Perbaiki, lalu kirim kembali. Jumlah peserta juga tidak boleh melebihi sisa kuota jadwal yang dipilih.

![Daftar kesalahan isian](d3-form-error)

Setelah semua benar, website membuat **kode pesanan** berformat `UT-XXXXXXXX` dan membuka halaman checkout.

# Bab 7. Checkout, Pembayaran Simulasi, dan Invoice

> **Pembayaran simulasi.** Tidak ada uang sungguhan yang diproses, tidak ada data kartu yang disimpan, dan tidak ada koneksi ke transaksi produksi Midtrans. Pilihan bank dan e-wallet hanya untuk mendemonstrasikan alur.

## 7.1 Halaman Checkout

Halaman checkout menampilkan **kode pesanan**, penunjuk langkah (Data Pemesan → Pembayaran → Invoice), pemberitahuan simulasi, serta **hitung mundur batas waktu pembayaran** selama 12 jam sejak pesanan dibuat. Ringkasan pesanan (paket, jadwal, pemesan, jumlah peserta, harga, total) tampil di sisi kanan.

![Halaman checkout: kode pesanan dan pemberitahuan simulasi](d3-checkout-atas)

> **Simpan kode pesanan** Anda. Kode ini diperlukan untuk membuka kembali checkout atau invoice melalui browser yang sama.

## 7.2 Memilih Metode Pembayaran

| Kelompok | Metode | Biaya layanan |
|---|---|---|
| Virtual Account | BCA Virtual Account | Rp 4.000 |
| Virtual Account | Mandiri Virtual Account | Rp 4.000 |
| QRIS & E-Wallet | QRIS | Tanpa biaya |
| QRIS & E-Wallet | GoPay | 2% dari total pesanan |
| QRIS & E-Wallet | OVO | 2% dari total pesanan |

![Pilihan metode pembayaran (1) dan hitung mundur (2)](d3-checkout-metode)

Klik salah satu metode. Biaya layanan akan ditambahkan pada total, dan tombol berubah menjadi **Bayar Rp … (Simulasi)**. Tombol bayar tidak aktif sebelum Anda memilih metode.

![Setelah memilih BCA Virtual Account: tombol bayar (1) dan ringkasan total (2)](d3-checkout-dipilih)

## 7.3 Menyelesaikan Pembayaran Simulasi

Klik **Bayar … (Simulasi)**. Tombol menampilkan *Memproses…* sebentar, lalu website otomatis membuka halaman **Invoice** dengan status **Lunas**.

> Bila hitung mundur habis sebelum Anda membayar, status pesanan menjadi **Kedaluwarsa** dan pembayaran tidak dapat dilanjutkan. Buat pesanan baru dari halaman detail paket.

## 7.4 Membaca Invoice

Invoice memuat: nomor invoice dan logo UNPAM TRIP, **status** pembayaran, data pemesan, kode pesanan, tanggal pemesanan dan pembayaran, metode serta nomor referensi simulasi, rincian paket (harga, jumlah peserta, subtotal), biaya layanan, **total dibayar**, serta daftar peserta.

![Halaman invoice dengan status Lunas](d3-invoice-penuh)

Gunakan **Cetak / Simpan PDF** untuk membuka dialog cetak browser; pilih *Simpan sebagai PDF* bila ingin menyimpan berkas. Tombol **Jelajahi trip lainnya** membawa Anda kembali ke daftar Open Trip.

> Pada bagian bawah invoice tertera bahwa dokumen ini bersifat simulasi (data uji) dan **bukan bukti pembayaran yang sah**.

## 7.5 Membuka Kembali Invoice

Invoice dapat dibuka lagi dengan alamat `invoice.html?code=KODE-PESANAN` pada **browser yang sama** tempat Anda memesan. Bila pesanan tidak ditemukan (misalnya karena ganti browser atau data browser dihapus), website menampilkan pesan *Pesanan tidak ditemukan* dan tautan menuju Open Trip.

# Bab 8. Menghubungi UNPAM TRIP dan Private Trip

## 8.1 Kanal Kontak

| Kanal | Keterangan |
|---|---|
| Email | halo@unpamtrip.com |
| WhatsApp / Telepon | 0851 2360 7821 |
| Alamat | Universitas Pamulang, Tangerang Selatan |
| Tombol WhatsApp | Tersedia di setiap halaman (pojok kanan bawah) dan di kartu pemesanan |

Nomor dan alamat email pada website ini merupakan data demonstrasi akademik.

## 8.2 Mengirim Pesan Lewat Formulir Kontak

Buka **Kontak** pada menu utama.

![Halaman Kontak Kami](d40-kontak)

1. Isi **Nama lengkap** (wajib).
2. Isi **Email** (opsional).
3. Pilih **Subjek** (wajib): Pertanyaan Open Trip, Private Trip, Pemesanan & Pembayaran, Kerja sama, atau Lainnya.
4. Tulis **Pesan** (wajib, maksimal 1.000 karakter).
5. Klik **Kirim Pesan**.

Pesan tidak disimpan di website: setelah Anda mengirim, WhatsApp dibuka di tab baru dengan pesan yang sudah terisi. **Tekan tombol kirim di WhatsApp** untuk menyelesaikan. Bila tab tidak terbuka, klik tautan *Buka WhatsApp di sini*.

![Peringatan bila kolom wajib belum diisi](d41-kontak-validasi)

## 8.3 Private Trip

Private Trip adalah perjalanan khusus untuk keluarga, kantor, komunitas, atau teman satu angkatan. Buka **Jelajahi → Private Trip**. Halaman menjelaskan keunggulan (jadwal fleksibel, itinerary disesuaikan, rombongan tertutup, harga menyesuaikan), tiga langkah pemesanan, contoh paket sebagai inspirasi, formulir, dan FAQ.

![Halaman Private Trip](d42-private-trip)

Cara meminta penawaran:

1. Klik **Minta Penawaran** atau gulir ke formulir.
2. Isi **Nama lengkap**, **Nomor WhatsApp**, dan **Email**.
3. Pilih **Tujuan** (opsional; dapat memilih *Belum tahu, mohon rekomendasi*).
4. Isi **Jumlah peserta**: minimal 2, maksimal 50 per permintaan. Untuk rombongan lebih besar gunakan WhatsApp.
5. Isi **Perkiraan tanggal** (opsional, tidak boleh tanggal yang sudah lewat) dan **Catatan**.
6. Klik **Kirim Permintaan**.

![Formulir Private Trip yang sudah terisi (1)](d43-private-form-terisi)

Bila berhasil, muncul pesan hijau beserta **kode permintaan** berformat `PT-XXXXXXXX`. Bila ada kolom yang belum sesuai, pesan merah menjelaskan perbaikannya.

![Pesan permintaan berhasil terkirim (1)](d44-private-sukses)

> **Catatan:** Formulir hanya permintaan penawaran, tidak mengikat, dan tidak mengharuskan pembayaran. Pada versi demonstrasi ini data permintaan disimpan di browser Anda. Untuk memastikan tim menerima kebutuhan Anda, gunakan juga tombol **Tanya via WhatsApp** pada halaman yang sama.

# Bab 9. Mengganti Bahasa

Website tersedia dalam **Bahasa Indonesia (ID)** dan **Bahasa Inggris (EN)**.

1. Cari tombol **ID** dan **EN** di bilah navigasi (di smartphone, buka menu terlebih dahulu bila perlu).
2. Klik **EN** untuk Bahasa Inggris atau **ID** untuk Bahasa Indonesia.
3. Halaman dimuat ulang dalam bahasa yang dipilih; bahasa aktif diberi tanda.

![Pengalih bahasa (1) dan halaman Beranda dalam Bahasa Inggris](d60-en-beranda)

Pilihan bahasa **diingat** oleh browser, sehingga halaman berikutnya langsung tampil dalam bahasa tersebut.

![Halaman Open Trip dalam Bahasa Inggris](d61-en-open-trip)

> **Catatan:** Terjemahan mencakup teks antarmuka dan konten halaman. Data yang Anda ketik sendiri, nama pada ulasan, dan nama tertentu tidak diterjemahkan. Bila ada teks yang masih berbahasa Indonesia, makna fitur tetap sama dengan panduan ini.

# Bab 10. Panduan Penggunaan Melalui Smartphone

Website menyesuaikan tata letak dengan lebar layar. Seluruh fitur pada bab-bab sebelumnya tersedia di smartphone.

## 10.1 Menu dan Beranda

Ketuk ikon **tiga garis** (kuning) di pojok kanan atas untuk membuka menu. Menu **Jelajahi** dapat diketuk untuk membuka Destinasi, Wisata Indonesia, dan Private Trip. Tombol ID/EN selalu terlihat di bilah atas.

![Beranda di smartphone](m01-beranda) ![Menu terbuka dengan tombol menu (1)](m02-menu)

## 10.2 Mencari dan Menyaring Paket

Di smartphone, panel filter berada di balik tombol **Filter**. Ketuk tombol tersebut untuk membuka panel geser, pilih filter, lalu ketuk **Terapkan**. Pencarian dan pengurutan berada di atas daftar paket.

![Halaman Open Trip di smartphone](m03-open-trip) ![Panel filter](m04-filter)

## 10.3 Membaca Detail Paket

Halaman detail menyusun galeri, deskripsi, itinerary, dan fasilitas secara vertikal. Bagian itinerary dapat diketuk untuk membuka rincian.

![Detail paket di smartphone](m05-detail) ![Itinerary dan fasilitas](m06-itinerary)

## 10.4 Memesan dari Smartphone

Alur pemesanan sama seperti Bab 6 dan Bab 7, hanya tampil dalam satu kolom. Kartu pemesanan (jadwal, jumlah peserta, **Pesan Sekarang**) berada di bagian bawah halaman detail; pada layar kecil tersedia pula bilah harga dengan tombol **Pesan Sekarang** yang melekat di bagian bawah layar.

![Kartu pemesanan di smartphone](m3-pilih-jadwal) ![Formulir pemesanan](m3-form-data) ![Daftar kesalahan isian](m3-form-error)

![Pilihan pembayaran](m3-checkout-metode) ![Metode terpilih](m3-checkout-dipilih) ![Invoice](m3-invoice)

## 10.5 Mengganti Bahasa dan Menggunakan Tablet

Tombol ID/EN pada smartphone ada di bilah atas, di samping ikon menu.

![Tombol bahasa di bilah atas smartphone (1)](m10-menu-bahasa)

Pada **tablet**, tata letak berada di antara desktop dan smartphone: kartu paket tampil satu kolom lebar dengan filter di balik tombol **Filter**.

![Beranda di tablet](t01-beranda) ![Open Trip di tablet](t02-open-trip)

# Bab 11. FAQ dan Solusi Kendala Umum

**Apakah saya harus membuat akun atau login?**
Tidak. Pemesanan dilakukan sebagai tamu. Website tidak memiliki halaman akun maupun dashboard pengguna.

**Apakah pembayaran di website ini sungguhan?**
Tidak. Pembayaran hanya simulasi. Tidak ada uang yang diproses, tidak ada data kartu yang disimpan, dan invoice bukan bukti pembayaran yang sah.

**Saya kehilangan kode pesanan. Bagaimana membuka invoice?**
Invoice hanya tersimpan di browser tempat Anda memesan dan dibuka dengan kode pesanan. Tanpa kode, hubungi tim lewat Kontak Kami; sebutkan nama paket dan nama pemesan.

**Pesan *Pesanan tidak ditemukan* muncul saat membuka invoice.**
Penyebab umum: kode salah ketik, memakai browser atau perangkat lain, atau data browser sudah dihapus (termasuk mode incognito yang ditutup). Buka dengan browser yang sama dan periksa kode.

**Status pesanan saya *Kedaluwarsa*.**
Batas waktu pembayaran adalah 12 jam. Setelah lewat, buat pesanan baru dari halaman detail paket.

**Jadwal yang saya inginkan tidak bisa dipilih / bertanda Penuh.**
Kuota jadwal tersebut sudah habis. Pilih jadwal lain atau kurangi jumlah peserta bila sisa kursi masih ada.

**Formulir pemesanan tidak mau lanjut.**
Baca kotak merah di atas formulir. Penyebab umum: email tidak valid, nomor WhatsApp kurang dari 8 karakter, nama peserta belum terisi, atau kotak persetujuan belum dicentang.

**Tombol *Bayar* tidak bisa diklik.**
Pilih lebih dulu satu metode pembayaran. Pastikan pula waktu pembayaran belum habis.

**Pencarian tidak menemukan paket.**
Periksa ejaan, gunakan kata kunci yang lebih singkat (misalnya nama destinasi), dan klik **Atur ulang** untuk menghapus filter yang masih aktif.

**Filter tidak bekerja atau halaman tampak kosong.**
Pastikan JavaScript aktif, lalu muat ulang halaman. Bila masih bermasalah, perbarui browser atau coba browser lain.

**Pesan formulir Kontak tidak terkirim.**
Formulir membuka WhatsApp; Anda harus menekan tombol kirim di WhatsApp. Bila tab tidak terbuka, izinkan *pop-up* untuk website ini atau klik tautan *Buka WhatsApp di sini*.

**Bagaimana kembali ke Bahasa Indonesia?**
Klik tombol **ID** pada bilah navigasi.

**Bagaimana menyimpan invoice sebagai PDF?**
Pada halaman invoice klik **Cetak / Simpan PDF**, lalu pilih *Simpan sebagai PDF* pada dialog cetak.

**Mengapa teks pada website menyebut *Sandbox*?**
Itu menandakan mode uji: tidak ada transaksi sungguhan. Website ini tidak terhubung ke transaksi produksi.

# Bab 12. Penutup

Manual Book ini telah menguraikan cara menggunakan website UNPAM TRIP, mulai dari menjelajah halaman, mencari dan memilih paket, membaca detail paket dan destinasi, memesan, checkout, invoice, hingga menghubungi tim dan mengganti bahasa.

Ingat bahwa pembayaran, harga, jadwal, rating, dan ulasan adalah **data demonstrasi akademik**, dan pembayaran hanya **simulasi**. Apabila Anda mengalami kendala yang belum dibahas di sini, silakan hubungi tim UNPAM TRIP melalui:

- Email: halo@unpamtrip.com
- WhatsApp / Telepon: 0851 2360 7821
- Alamat: Universitas Pamulang, Tangerang Selatan

Terima kasih telah menggunakan UNPAM TRIP. Selamat menjelajah Indonesia!
