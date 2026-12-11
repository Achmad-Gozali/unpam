# -*- coding: utf-8 -*-
# Isi PANDUAN PRESENTASI. Struktur: daftar bab; tiap bab berisi blok.
# Blok: ('p', teks) ('ul', [..]) ('h2', teks) ('fig', [(nama, caption)]) ('table', header, rows)
#       ('note', teks) ('page', dict) -> kartu satu halaman, ('qa', [(tanya, jawab)])

def page(file, judul, fungsi, fitur, tombol, say):
    return ('page', dict(file=file, judul=judul, fungsi=fungsi, fitur=fitur, tombol=tombol, say=say))

CH = []

# ---------------------------------------------------------------- BAB 1
CH.append(('Bab 1. Gambaran Umum Website', [
('p', 'UNPAM TRIP adalah website <b>open trip</b> (paket perjalanan wisata berkelompok) yang dibuat sebagai proyek mahasiswa Universitas Pamulang. Pengunjung dapat melihat paket perjalanan, membaca informasi destinasi, lalu <b>mensimulasikan pemesanan</b> sampai mendapat invoice. Seluruh website dibuat dengan <b>HTML, CSS, dan JavaScript murni</b> (tanpa framework, tanpa server database).'),
('h2', '1.1 Hal yang perlu diingat sebelum presentasi'),
('ul', [
 '<b>Semua data adalah data demonstrasi.</b> Harga, jadwal, rating, dan ulasan dibuat untuk keperluan akademik. Footer setiap halaman juga menyebutkan hal ini.',
 '<b>Pembayaran hanya simulasi.</b> Tidak ada uang yang diproses dan tidak ada koneksi ke layanan pembayaran asli. Pada halaman pemesanan memang tertulis kata "Midtrans Sandbox", tetapi di kode tidak ada integrasi Midtrans; yang berjalan adalah simulasi sederhana di browser.',
 '<b>Tidak ada server atau database.</b> Data pesanan, kuota kursi, dan permintaan Private Trip disimpan di <i>localStorage</i> browser yang dipakai. Artinya pesanan hanya bisa dibuka lagi di browser yang sama.',
 '<b>Tidak ada halaman login, admin, maupun dashboard pengguna.</b> Pemesanan dilakukan sebagai tamu, tanpa akun.',
]),
('h2', '1.2 Unsur yang muncul di hampir semua halaman'),
('table', ['Unsur', 'Fungsi dan cara menjelaskannya'], [
 ['Navbar (menu atas)', 'Berisi logo, menu <b>Beranda, Open Trip, Jelajahi, Tentang Kami, Kontak</b>. Menu <b>Jelajahi</b> membuka daftar turun berisi Destinasi, Wisata Indonesia, dan Private Trip. Di beranda navbar transparan di atas foto, lalu menjadi putih saat halaman digulir. Di layar ponsel menu berubah menjadi tombol hamburger.'],
 ['Pengalih bahasa ID / EN', 'Dua tombol bendera di navbar. Pilihan bahasa disimpan di browser (localStorage), halaman dimuat ulang, lalu teks diterjemahkan memakai kamus bahasa Inggris yang dimuat hanya saat EN dipilih.'],
 ['Tombol WhatsApp melayang', 'Tombol hijau di pojok kanan bawah yang membuka chat WhatsApp UNPAM TRIP dengan pesan pembuka otomatis. Di ponsel, tombol ini disembunyikan sementara ketika thumbnail slider beranda terlihat agar tidak menutupinya.'],
 ['Footer', 'Berisi deskripsi singkat, tautan Jelajahi (Beranda, Open Trip, Destinasi, Wisata, Private Trip, Tentang Kami, Artikel), Bantuan (Kontak, Minta Penawaran, Kebijakan Privasi, Syarat &amp; Ketentuan, Pengembalian Dana), alamat, nomor telepon, email, dan ikon media sosial.'],
 ['Breadcrumb', 'Jejak navigasi kecil di banner halaman dalam, misalnya "Beranda / Open Trip / Bromo Sunrise Escape". Berguna untuk kembali satu tingkat.'],
]),
('fig', [('d01-beranda-hero', 'Beranda dengan navbar, pengalih bahasa ID/EN, dan tombol WhatsApp melayang'), ('d04-menu-jelajahi', 'Menu "Jelajahi" membuka tiga pilihan')]),
('h2', '1.3 Alur besar website'),
('p', 'Cara paling mudah menceritakan website ini adalah sebagai sebuah perjalanan pengunjung:'),
('ul', [
 '<b>Menemukan</b>: Beranda, Destinasi, Wisata Indonesia, Artikel.',
 '<b>Memilih</b>: Open Trip (cari, filter, urutkan) lalu Detail Paket.',
 '<b>Memesan</b>: Formulir Pemesanan, Pembayaran (simulasi), Invoice.',
 '<b>Bertanya</b>: Kontak (lewat WhatsApp), Private Trip (permintaan penawaran), Tentang Kami.',
]),
]))

# ---------------------------------------------------------------- BAB 2
CH.append(('Bab 2. Peta Halaman Website', [
('p', 'Project ini terdiri dari <b>65 berkas HTML</b> yang tersusun dalam folder per fungsi (<code>pages/</code>, <code>trips/</code>, <code>bookings/</code>, <code>destinations/</code>, <code>articles/</code>, ditambah beberapa halaman inti di folder utama). Alamat website memakai <b>URL bersih tanpa .html</b>. Versi sebelumnya punya 70 halaman: lima halaman pengalihan lama kini digantikan redirect 301, jadi seluruh 70 alamat lama tetap berfungsi. Jumlah sudah dicocokkan dengan isi folder project.'),
('table', ['Kategori', 'Jumlah', 'Alamat (URL)', 'Dibahas di'], [
 ['Beranda', '1', '/', 'Bab 3'],
 ['Daftar Open Trip', '1', '/open-trip', 'Bab 4'],
 ['Detail paket trip', '15', '/trips/&lt;paket&gt;', 'Bab 4'],
 ['Daftar destinasi', '1', '/destinations', 'Bab 5'],
 ['Detail destinasi', '13', '/destinations/&lt;destinasi&gt;', 'Bab 5'],
 ['Wisata Indonesia', '1', '/explore-indonesia', 'Bab 6'],
 ['Private Trip', '1', '/private-trip', 'Bab 7'],
 ['Formulir pemesanan', '15', '/bookings/&lt;paket&gt;', 'Bab 8'],
 ['Pembayaran dan Invoice', '2', '/checkout, /invoice', 'Bab 8'],
 ['Tentang Kami', '1', '/about', 'Bab 9'],
 ['Kontak', '1', '/contact', 'Bab 10'],
 ['Artikel (daftar + isi)', '9', '/articles + /articles/&lt;artikel&gt; (8)', 'Bab 11'],
 ['Kebijakan', '3', '/privacy-policy, /terms, /refund-policy', 'Bab 12'],
 ['Halaman tidak ditemukan', '1', '404 (otomatis)', 'Bab 12'],
 ['<b>Total</b>', '<b>65</b>', '', ''],
]),
('note', '<b>Sebelum menyebut angka di depan dosen:</b> 15 paket open trip dan 13 destinasi adalah isi katalog. Karena tiap paket punya halaman detail dan halaman booking sendiri, jumlah halaman menjadi 65. Lima alamat lama (paket, detail, pesan, tentang, kontak) kini hanya redirect, bukan halaman.'),
('h2', '2.1 Daftar 15 paket open trip'),
('table', ['Paket', 'Kategori', 'Provinsi', 'Harga promo', 'Durasi'], [
 ['Bromo Sunrise Escape', 'Wisata Alam', 'Jawa Timur', 'Rp 899.000', '2H1M'],
 ['Ijen Blue Fire Trek', 'Petualangan', 'Jawa Timur', 'Rp 975.000', '2H1M'],
 ['Karimunjawa Island Hopping', 'Wisata Bahari', 'Jawa Tengah', 'Rp 1.590.000', '3H2M'],
 ['Nusa Penida Cliff &amp; Coast', 'Pulau &amp; Pantai', 'Bali', 'Rp 1.450.000', '3H2M'],
 ['Labuan Bajo Komodo Voyage', 'Wisata Bahari', 'Nusa Tenggara Timur', 'Rp 2.790.000', '3H2M'],
 ['Raja Ampat Wayag &amp; Piaynemo', 'Wisata Bahari', 'Papua Barat Daya', 'Rp 6.990.000', '5H4M'],
 ['Danau Toba Samosir Heritage', 'Budaya &amp; Sejarah', 'Sumatera Utara', 'Rp 1.550.000', '3H2M'],
 ['Sumba Savana &amp; Weekuri', 'Wisata Alam', 'Nusa Tenggara Timur', 'Rp 3.290.000', '4H3M'],
 ['Lombok &amp; Tiga Gili Getaway', 'Pulau &amp; Pantai', 'Nusa Tenggara Barat', 'Rp 1.390.000', '3H2M'],
 ['Wakatobi Reef &amp; Hoga', 'Wisata Bahari', 'Sulawesi Tenggara', 'Rp 3.790.000', '4H3M'],
 ['Baduy Dalam Cultural Trekking', 'Budaya &amp; Sejarah', 'Banten', 'Rp 599.000', '2H1M'],
 ['Derawan &amp; Maratua Jellyfish Escape', 'Wisata Bahari', 'Kalimantan Timur', 'Rp 3.990.000', '4H3M'],
 ['Tana Toraja Tongkonan Journey', 'Budaya &amp; Sejarah', 'Sulawesi Selatan', 'Rp 1.990.000', '3H2M'],
 ['Sabang Pulau Weh Explorer', 'Pulau &amp; Pantai', 'Aceh', 'Rp 1.690.000', '3H2M'],
 ['Yogyakarta Borobudur &amp; Merapi', 'Budaya &amp; Sejarah', 'DI Yogyakarta', 'Rp 949.000', '3H2M'],
]),
('p', 'Singkatan durasi: <b>2H1M</b> = 2 hari 1 malam. Setiap paket punya 3 jadwal keberangkatan.'),
('h2', '2.2 Daftar 13 destinasi'),
('p', 'Gunung Bromo (Jawa Timur), Karimunjawa (Jawa Tengah), Nusa Penida (Bali), Labuan Bajo (NTT), Raja Ampat (Papua Barat Daya), Danau Toba (Sumatera Utara), Lombok &amp; Tiga Gili (NTB), Wakatobi (Sulawesi Tenggara), Suku Baduy (Banten), Derawan &amp; Maratua (Kalimantan Timur), Tana Toraja (Sulawesi Selatan), Sabang / Pulau Weh (Aceh), dan Yogyakarta (DI Yogyakarta).'),
]))

# ---------------------------------------------------------------- BAB 3 BERANDA
CH.append(('Bab 3. Beranda', [
page('/', 'Beranda',
 'Pintu masuk website. Memperkenalkan UNPAM TRIP, menampilkan destinasi unggulan lewat slider, dan memberi jalan pintas untuk mencari trip.',
 [
 '<b>Hero slider</b>: 5 destinasi (Gunung Bromo, Labuan Bajo, Raja Ampat, Nusa Penida, Danau Toba). Setiap slide menampilkan nama, provinsi, deskripsi singkat, dan harga "Mulai Rp ...".',
 '<b>Thumbnail slider</b>: lima gambar kecil di bawah hero. Klik salah satu untuk pindah destinasi. Pada thumbnail aktif ada bilah progres tipis yang menjadi timer pergantian otomatis.',
 '<b>Kotak pencarian</b> (Cari Trip): kolom kata kunci, tanggal, dan jumlah peserta (1–10 orang).',
 '<b>Bagian Destinasi</b>: kartu provinsi favorit dan jumlah paketnya.',
 '<b>Open trip pilihan editor</b> dan <b>Trip paling banyak diulas</b>: kartu paket berisi rating, tanggal berangkat terdekat, harga coret, dan label diskon (misalnya "Hemat 14%").',
 '<b>Provinsi trending</b>: peringkat #1 sampai #5 berdasarkan jumlah paket.',
 '<b>Kenapa UNPAM TRIP</b>: empat alasan (harga transparan, itinerary tertata, dan seterusnya).',
 '<b>Ajakan bertindak</b>: Konsultasi Gratis (WhatsApp), Private Trip, serta angka ringkas 15 paket, 13 provinsi, maksimal 10 peserta.',
 '<b>Cerita &amp; tips perjalanan</b>: cuplikan artikel.',
 ],
 [
 ('Lihat Paket', 'Menuju halaman detail paket dari destinasi yang sedang tampil di slider.'),
 ('Semua Destinasi', 'Menuju halaman Destinasi.'),
 ('Thumbnail', 'Mengganti slide. Panah kiri/kanan di keyboard juga bisa dipakai saat thumbnail difokuskan.'),
 ('Cari Trip', 'Mengirim kata kunci dan tanggal ke halaman Open Trip, yang langsung menyaring daftar.'),
 ('Lihat semua trip / Lihat populer', 'Membuka Open Trip diurutkan berdasarkan rating atau popularitas.'),
 ('Konsultasi Gratis', 'Membuka WhatsApp dengan pesan pembuka otomatis.'),
 ],
 'Ini halaman beranda UNPAM TRIP. Begitu dibuka, pengunjung langsung melihat foto besar destinasi yang berganti otomatis tiap beberapa detik, lengkap dengan harga mulai dari. Kalau pengunjung sudah punya tujuan, mereka bisa langsung mengetik di kotak pencarian di bawah slider. Kalau masih bingung, tinggal gulir ke bawah: ada paket pilihan editor, paket paling banyak diulas, provinsi trending, dan alasan memilih kami.'),
('fig', [('d01-beranda-hero', 'Hero slider: judul, harga, tombol Lihat Paket, dan thumbnail destinasi'), ('d02-beranda-cari', 'Kotak pencarian Cari Trip di bawah slider')]),
('h2', '3.1 Cara kerja slider (untuk dijelaskan)'),
('ul', [
 '<b>Otomatis berganti</b> setiap sekitar 6,5 detik. Foto berikutnya dimuat dulu sebelum tampil agar tidak berkedip.',
 '<b>Berhenti sementara</b> saat kursor berada di atas slider, saat elemen di dalamnya difokuskan, atau saat disentuh di ponsel. Pergantian juga berhenti ketika tab browser tidak sedang dilihat.',
 '<b>Geser jari</b> ke kiri/kanan pada foto di ponsel untuk berpindah destinasi.',
 'Jika pengguna mengaktifkan pengaturan sistem <i>"kurangi gerakan"</i>, slider tidak berganti otomatis; pengguna berpindah manual lewat thumbnail.',
 'Catatan jujur: kode slider mendukung tombol jeda/putar, tetapi tombol itu tidak ada di tampilan beranda saat ini. Jangan sebut tombol jeda saat presentasi.',
]),
('h2', '3.2 Fitur pencarian di beranda'),
('ul', [
 '<b>Kata kunci</b> dicocokkan dengan teks pencarian tiap paket di halaman Open Trip (nama dan lokasi paket).',
 '<b>Tanggal</b> menyaring paket yang punya jadwal berangkat pada atau setelah tanggal itu.',
 '<b>Jumlah peserta</b> tampil di formulir tetapi <b>tidak ikut menyaring</b> daftar trip. Kode sengaja mengabaikannya saat dikirim. Bila ditanya, jawab bahwa jumlah peserta diisi nanti di halaman pemesanan.',
]),
('fig', [('d04-menu-jelajahi', 'Menu Jelajahi di navbar'), ('d56-footer', 'Footer: tautan, kontak, dan catatan data demo')]),
('fig', [('m01-beranda', 'Beranda di ponsel'), ('m02-menu', 'Menu hamburger di ponsel')]),
]))

# ---------------------------------------------------------------- BAB 4 OPEN TRIP
CH.append(('Bab 4. Open Trip dan Detail Paket', [
page('/open-trip', 'Daftar Open Trip',
 'Katalog 15 paket. Di sinilah pengunjung mencari, menyaring, mengurutkan, dan membandingkan paket.',
 [
 '<b>Kotak pencarian</b> kata kunci (nama trip, destinasi, atau provinsi) dan menu <b>Urutkan</b>.',
 '<b>Panel filter</b> di sisi kiri (desktop) atau tombol <b>Filter</b> yang membuka panel samping (ponsel): Kategori, Provinsi, Durasi, Harga per orang (kolom min, maks, dan slider), serta tanggal keberangkatan paling awal.',
 '<b>Kartu trip</b>: foto, label diskon, lokasi, rating, durasi, jadwal terdekat, maksimal peserta, dan harga.',
 '<b>Penghitung hasil</b>: "15 trip ditemukan · menampilkan 1–9".',
 '<b>Paginasi</b>: 9 trip per halaman, jadi 15 paket tampil dalam 2 halaman.',
 '<b>Tampilan kosong</b> bila tidak ada hasil, dengan tombol Atur ulang filter.',
 ],
 [
 ('Cari', 'Menerapkan kata kunci tanpa memuat ulang halaman.'),
 ('Urutkan', 'Lima pilihan: Terpopuler, Harga Terendah, Harga Tertinggi, Terbaru, Rating Tertinggi.'),
 ('Terapkan (di filter)', 'Menerapkan semua centang dan rentang harga/tanggal. Di ponsel panel otomatis menutup.'),
 ('Atur ulang', 'Mengosongkan semua filter dan kata kunci.'),
 ('Slider harga', 'Menggeser batas harga maksimum; angkanya ikut tampil di kolom "Maks".'),
 ('Angka halaman, ‹ ›', 'Pindah halaman daftar; halaman otomatis digulir ke atas daftar.'),
 ('Lihat Detail', 'Membuka halaman detail paket.'),
 ],
 'Di sini pengunjung bisa melihat semua paket kami. Misalnya saya ketik "Bali" lalu klik Cari, daftar langsung menyempit tanpa halaman dimuat ulang. Saya juga bisa mencentang kategori Wisata Bahari dan mengatur harga maksimum, lalu mengurutkan dari harga termurah. Semua pilihan ini ikut tertulis di alamat halaman, jadi hasil pencarian bisa dibagikan lewat tautan.'),
('fig', [('d05-open-trip', 'Halaman Open Trip: filter di kiri, kartu trip di kanan'), ('d07-open-trip-cari', 'Hasil setelah mengetik kata kunci')]),
('fig', [('d09-open-trip-filter', 'Filter kategori dan harga diterapkan'), ('d08-open-trip-urut', 'Daftar diurutkan berdasarkan harga')]),
('fig', [('d10b-paginasi', 'Paginasi di bagian bawah daftar'), ('d11-open-trip-kosong', 'Tampilan bila tidak ada trip yang cocok')]),
('h2', '4.1 Cara kerja pencarian dan filter'),
('ul', [
 'Semua 15 kartu sudah ada di halaman; JavaScript hanya <b>menyembunyikan atau menampilkan</b> kartu sesuai syarat. Karena itu hasilnya instan.',
 'Aturan antar-filter: harus memenuhi <b>semua</b> kelompok (kategori DAN provinsi DAN durasi DAN harga). Di dalam satu kelompok, memilih beberapa centang berarti <b>salah satu</b> cocok (misalnya Bali atau Lombok).',
 'Durasi "4 hari atau lebih" mencakup paket 4 hari ke atas.',
 'Filter tanggal: paket tampil bila punya setidaknya satu jadwal pada atau setelah tanggal yang dipilih.',
 'Status pencarian ditulis ke alamat (misalnya <code>?q=bromo&amp;sort=termurah</code>). Tombol Back/Forward browser tetap berfungsi, dan tautan bisa dibagikan.',
 'Urutan "Terpopuler" memakai jumlah dilihat lalu jumlah ulasan; "Terbaru" memakai tanggal dibuat; "Rating Tertinggi" memakai rating lalu jumlah ulasan.',
]),
('fig', [('m03-open-trip', 'Open Trip di ponsel dengan tombol Filter')]),

page('/trips/&lt;paket&gt; (15 halaman)', 'Detail Paket Trip',
 'Informasi lengkap satu paket supaya pengunjung yakin sebelum memesan. Ke-15 halaman memakai susunan yang sama, hanya isinya berbeda. Contoh yang dipakai: Bromo Sunrise Escape 2H1M.',
 [
 '<b>Banner</b>: kategori, nama paket, lokasi, rating dan jumlah ulasan.',
 '<b>Galeri foto</b>: 5 foto dengan tombol "Lihat 5 foto". Klik foto membuka <i>lightbox</i> (tampilan layar penuh).',
 '<b>Tab navigasi</b>: Deskripsi, Itinerary, Fasilitas, Lokasi, FAQ, Ulasan. Tab ikut menyala sesuai bagian yang sedang dilihat (scroll-spy).',
 '<b>Deskripsi</b> dengan tombol Selengkapnya, plus daftar sorotan trip.',
 '<b>Itinerary</b> per hari dalam bentuk akordeon, lengkap dengan jam kegiatan.',
 '<b>Fasilitas</b>: kolom "Termasuk" dan "Tidak termasuk".',
 '<b>Lokasi</b>: titik kumpul, alamat, peta, dan tombol Google Maps.',
 '<b>FAQ</b> (akordeon) dan <b>Ulasan peserta</b> (skor rata-rata, sebaran bintang, daftar ulasan).',
 '<b>Trip terkait</b>: rekomendasi paket lain.',
 '<b>Kartu pemesanan di sisi kanan</b>: harga promo dan harga coret, durasi, maksimal peserta, pilihan jadwal, jumlah peserta.',
 ],
 [
 ('Lihat 5 foto / klik foto', 'Membuka lightbox. Di dalamnya ada panah kiri/kanan, tombol tutup, dan keterangan "(1/5)". Keyboard: panah kiri/kanan untuk ganti foto, Esc untuk menutup.'),
 ('Tab (Deskripsi, Itinerary, dst.)', 'Menggulir halus ke bagian terkait dan memperbarui alamat (#itinerary).'),
 ('Selengkapnya', 'Membuka teks deskripsi penuh; berubah menjadi Lebih sedikit. Tombol disembunyikan bila teks sudah pendek.'),
 ('Pilih jadwal (radio)', 'Memilih satu dari 3 tanggal keberangkatan. Tampil sisa kursi.'),
 ('Jumlah peserta', 'Pilihan 1–10 orang.'),
 ('Pesan Sekarang', 'Menuju formulir pemesanan; jadwal dan jumlah peserta yang dipilih ikut terbawa.'),
 ('Tanya via WhatsApp', 'Membuka WhatsApp dengan pesan yang sudah memuat nama paket, jadwal, dan jumlah peserta.'),
 ('Buka di Google Maps', 'Membuka lokasi titik kumpul di Google Maps.'),
 ],
 'Ini halaman detail salah satu paket, contohnya Bromo Sunrise Escape. Dari atas ada foto-foto yang bisa dibuka layar penuh. Lalu ada tab: kalau diklik "Itinerary", halaman turun ke rencana hari pertama dan kedua lengkap dengan jamnya. Di sebelah kanan ada kartu pemesanan yang selalu ikut terlihat saat menggulir: tinggal pilih jadwal, pilih jumlah peserta, lalu klik Pesan Sekarang. Pilihan tadi otomatis dibawa ke formulir.'),
('fig', [('d12b-detail-galeri-tab', 'Galeri foto dan tab navigasi'), ('d13-detail-deskripsi', 'Deskripsi, sorotan, dan kartu pemesanan di kanan')]),
('fig', [('d14-detail-itinerary', 'Itinerary per hari (akordeon)'), ('d15-detail-fasilitas', 'Fasilitas dan peta lokasi')]),
('fig', [('d16-detail-faq', 'Pertanyaan umum (FAQ)'), ('d17-detail-ulasan', 'Ulasan peserta')]),
('fig', [('d19-lightbox', 'Lightbox foto layar penuh dengan panah dan keterangan')]),
('ul', [
 '<b>Tautan Pesan Sekarang</b> dibuat dinamis: begitu jadwal atau jumlah peserta diganti, alamat tombol ikut berubah menjadi <code>/bookings/...?schedule=...&amp;people=...</code>.',
 'Harga di kartu sama untuk semua jadwal pada paket yang sama (data demo).',
 'Ke-15 halaman detail dibuat dari satu pola susunan dan satu berkas data, sehingga konsisten.',
]),
]))

# ---------------------------------------------------------------- BAB 5 DESTINASI
CH.append(('Bab 5. Destinasi dan Detail Destinasi', [
page('/destinations', 'Daftar Destinasi',
 'Katalog 13 destinasi, masing-masing satu provinsi. Cocok untuk pengunjung yang memilih berdasarkan tempat, bukan berdasarkan paket.',
 [
 '<b>Pencarian</b> nama destinasi atau lokasi.',
 '<b>Tombol "Semua Destinasi (13)"</b> dan <b>Pilih Provinsi</b>.',
 '<b>Filter provinsi</b>: di desktop berupa kotak pop-up dengan kolom cari provinsi, daftar centang beserta jumlahnya, serta tombol Atur ulang dan Terapkan. Di ponsel tampil sebagai panel dari bawah (bottom sheet).',
 '<b>Chip filter aktif</b>: bila filter dipakai, muncul label provinsi yang bisa dihapus satu per satu.',
 '<b>Penghitung</b>: "Menampilkan 3 dari 13 destinasi".',
 '<b>Kartu destinasi</b>: foto, provinsi, waktu terbaik berkunjung, judul cerita, dan tiga objek wisata utama.',
 '<b>Ajakan</b> "Tidak menemukan yang cocok?" menuju Private Trip.',
 ],
 [
 ('Cari', 'Mengirim kata kunci ke halaman ini; kartu disaring.'),
 ('Pilih Provinsi', 'Membuka/menutup panel provinsi. Esc atau klik di luar panel menutupnya.'),
 ('Semua provinsi', 'Pilihan khusus yang berarti tidak ada batasan provinsi.'),
 ('Terapkan', 'Menerapkan provinsi yang dicentang (boleh lebih dari satu).'),
 ('Atur ulang', 'Menghapus semua filter provinsi.'),
 ('Jelajahi Destinasi', 'Membuka halaman detail destinasi.'),
 ],
 'Kalau pengunjung ingin memilih berdasarkan tempat, mereka datang ke halaman Destinasi. Ada 13 destinasi dari Aceh sampai Papua. Misalnya saya ingin melihat yang di Bali dan Jawa Timur, saya klik Pilih Provinsi, centang dua provinsi itu, lalu Terapkan. Kartu yang tidak cocok hilang, dan di bawah tombol muncul label provinsi yang dipilih.'),
('fig', [('d20-destinasi', 'Halaman Destinasi dengan pencarian dan tombol provinsi')]),
('h2', '5.1 Tentang filter provinsi'),
('ul', [
 'Alamat halaman ikut berubah, misalnya <code>?provinsi=Bali,Jawa+Timur</code>; tautan itu bisa dibuka langsung dan filter langsung aktif.',
 'Tombol "Semua Destinasi" otomatis menyala bila tidak ada provinsi terpilih.',
 'Bila hasil kosong, muncul pesan "tidak ditemukan" dengan tombol atur ulang.',
]),
page('/destinations/&lt;destinasi&gt; (13 halaman)', 'Detail Destinasi',
 'Memperkenalkan satu destinasi lewat cerita dan panduan praktis, lalu mengarahkan ke paket trip yang tersedia. Contoh: Gunung Bromo.',
 [
 '<b>Banner</b> dengan nama destinasi, provinsi, judul cerita, dan galeri foto (tombol "+4 foto" membuka lightbox).',
 '<b>Cerita destinasi</b> dan alasan layak dikunjungi.',
 '<b>Daya tarik &amp; objek wisata</b>, <b>Aktivitas yang bisa dilakukan</b>, dan <b>Kuliner khas</b> daerah tersebut.',
 '<b>Tips perjalanan</b> dan <b>Waktu terbaik berkunjung</b>.',
 '<b>Paket open trip</b> yang tersedia di provinsi tersebut, dan <b>Destinasi lainnya</b>.',
 ],
 [
 ('Lihat N paket', 'Menggulir ke bagian paket open trip di halaman yang sama.'),
 ('+4 foto / foto galeri', 'Membuka lightbox yang sama seperti di halaman detail paket.'),
 ('Kartu paket', 'Menuju detail paket.'),
 ],
 'Halaman ini fungsinya seperti pemandu singkat. Pengunjung membaca cerita Bromo, objek wisata, aktivitas, kuliner, dan tips. Di bagian bawah ada paket-paket yang bisa dipesan, jadi setelah tertarik mereka bisa langsung lanjut.'),
('fig', [('d22-destinasi-detail', 'Detail destinasi Gunung Bromo')]),
('note', 'Catatan: pada halaman destinasi Bromo, daftar objek wisata juga memuat tempat lain di Jawa Timur (misalnya kawasan Ijen) karena paket yang ditampilkan dikelompokkan per provinsi. Jika ditanya, jelaskan hal ini.'),
]))

# ---------------------------------------------------------------- BAB 6 WISATA
CH.append(('Bab 6. Wisata Indonesia', [
page('/explore-indonesia', 'Wisata Indonesia',
 'Halaman edukasi yang lebih luas daripada katalog: mengenalkan keindahan Indonesia (alam, budaya, kuliner) sebelum pengunjung memilih paket. Isinya bersifat panduan, bukan transaksi.',
 [
 '<b>Hero bergambar</b> (Borobudur, Danau Bratan Bali, Kelimutu, Raja Ampat, Rinjani) dengan titik indikator dan angka ringkas: 38 provinsi, 17.000+ pulau, 700+ bahasa daerah, 1.300+ suku bangsa.',
 '<b>Mengapa Harus Mengunjungi Indonesia?</b> Lima alasan: alam, ribuan pulau, budaya, kuliner, dan ragam pengalaman.',
 '<b>Jelajahi Keindahan Nusantara</b>: tujuh kawasan (Sumatra, Jawa, Bali dan Nusa Tenggara, Kalimantan, Sulawesi, Maluku, Papua). Ada deretan tombol kawasan yang menggulir ke bagian kawasan terkait, dan kartu provinsi yang menuju detail destinasi.',
 '<b>Destinasi Ikonik</b>, <b>Pengalaman Wisata</b>, <b>Kuliner Khas</b>, dan <b>Budaya &amp; Keunikan Nusantara</b>.',
 '<b>Mengapa bersama UNPAM TRIP</b> dan <b>Rekomendasi Open Trip</b>.',
 ],
 [
 ('Lihat Panduan', 'Membuka panduan destinasi Yogyakarta (salah satu destinasi di slide hero).'),
 ('Mulai Menjelajah', 'Menggulir ke bagian Nusantara.'),
 ('Tombol kawasan', 'Menggulir ke kawasan yang dipilih (Sumatra, Jawa, dan seterusnya).'),
 ('Titik indikator hero', 'Pindah ke gambar hero tertentu.'),
 ('Semua destinasi / Semua paket', 'Menuju Destinasi atau Open Trip.'),
 ('Rencanakan Private Trip', 'Menuju halaman Private Trip.'),
 ],
 'Halaman ini kami buat sebagai bacaan pengantar. Sebelum orang memutuskan membeli paket, mereka bisa kenal dulu Indonesia: kenapa layak dikunjungi, kawasan apa saja, makanan khas, dan budayanya. Dari setiap kawasan ada tautan ke destinasi di provinsi terkait, dan di akhir halaman ada rekomendasi paket.'),
('fig', [('d51-wisata', 'Halaman Wisata Indonesia')]),
('note', 'Angka seperti 38 provinsi dan 17.000+ pulau adalah informasi umum yang tertulis di halaman, bukan data dari katalog. Katalog UNPAM TRIP sendiri mencakup 13 provinsi.'),
]))

# ---------------------------------------------------------------- BAB 7 PRIVATE
CH.append(('Bab 7. Private Trip', [
page('/private-trip', 'Private Trip',
 'Untuk rombongan yang ingin perjalanan khusus (keluarga, kantor, komunitas). Pengunjung mengisi formulir untuk meminta penawaran; harga tidak langsung ditampilkan.',
 [
 '<b>Keunggulan</b>: jadwal fleksibel, itinerary disesuaikan, rombongan tertutup, harga menyesuaikan jumlah peserta.',
 '<b>Tiga langkah</b>: isi formulir, konsultasi, terima penawaran.',
 '<b>Inspirasi tujuan</b>: kartu paket contoh dengan "acuan harga open trip".',
 '<b>Formulir permintaan penawaran</b>: nama, WhatsApp, email, paket/tujuan (pilihan), jumlah peserta, tanggal rencana, catatan.',
 '<b>FAQ</b> empat pertanyaan (akordeon).',
 ],
 [
 ('Minta Penawaran', 'Menggulir ke formulir.'),
 ('Tanya via WhatsApp', 'Membuka WhatsApp dengan pesan tentang private trip.'),
 ('Kirim Permintaan', 'Memeriksa isian lalu menampilkan pesan sukses berisi kode PT-XXXXXXXX, atau daftar kesalahan.'),
 ('Lihat (pada kartu)', 'Membuka detail paket contoh.'),
 ],
 'Kalau yang ikut satu rombongan sendiri, misalnya satu kelas atau satu kantor, mereka tidak perlu menunggu jadwal open trip. Cukup isi formulir: tujuan, jumlah orang, dan tanggal. Tim kami nanti menyiapkan penawarannya. Mengirim formulir bukan berarti harus membayar.'),
('fig', [('d42-private-trip', 'Halaman Private Trip'), ('d43-private-form-terisi', 'Formulir terisi'), ('d44-private-sukses', 'Pesan sukses dengan kode permintaan')]),
('h2', '7.1 Aturan isian formulir'),
('table', ['Kolom', 'Aturan'], [
 ['Nama lengkap', 'Wajib diisi'],
 ['Nomor WhatsApp', '8–20 karakter berisi angka, +, -, spasi, atau tanda kurung'],
 ['Email', 'Format email harus benar'],
 ['Jumlah peserta', 'Minimal 2 dan maksimal 50. Di atas 50 diminta menghubungi lewat WhatsApp'],
 ['Tanggal', 'Boleh kosong; bila diisi tidak boleh tanggal yang sudah lewat'],
]),
('note', '<b>Penting:</b> permintaan hanya <b>disimpan di browser</b> (localStorage) dan tidak dikirim ke server atau email. Kode PT-... dibuat acak oleh browser. Jangan menyebut bahwa tim akan benar-benar menerima data ini; katakan bahwa ini simulasi alur pengajuan.'),
]))

# ---------------------------------------------------------------- BAB 8 BOOKING
CH.append(('Bab 8. Booking, Checkout, dan Invoice', [
('p', 'Alur pemesanan terdiri dari tiga langkah yang ditandai di bagian atas halaman: <b>1 Data Pemesan, 2 Pembayaran, 3 Invoice</b>. Seluruhnya berjalan di browser tanpa login.'),
('table', ['Langkah', 'Halaman', 'Hasil'], [
 ['1', '/bookings/&lt;paket&gt;', 'Pilih jadwal, isi data, kirim. Pesanan dibuat dengan status "Menunggu Pembayaran" dan kode UT-XXXXXXXX.'],
 ['2', '/checkout?code=UT-...', 'Pilih metode pembayaran lalu klik Bayar (simulasi). Status berubah menjadi "Lunas".'],
 ['3', '/invoice?code=UT-...', 'Invoice dengan rincian, status, daftar peserta, dan tombol cetak.'],
]),
page('/bookings/&lt;paket&gt; (15 halaman)', 'Formulir Pemesanan',
 'Mengumpulkan data pemesan dan peserta untuk satu paket. Ke-15 halaman identik; yang berbeda hanya paket, jadwal, dan harga.',
 [
 '<b>1 Pilih jadwal</b>: tiga tanggal dengan sisa kursi dan harga per orang.',
 '<b>2 Data pemesan</b>: nama lengkap, email, nomor WhatsApp, jumlah peserta (tombol − dan +, rentang 1–10).',
 '<b>3 Data peserta</b>: baris peserta muncul sesuai jumlah (nama, jenis kelamin, nomor identitas yang boleh dikosongkan). Ada kolom catatan (opsional).',
 '<b>Kotak persetujuan</b> syarat &amp; ketentuan.',
 '<b>Ringkasan di kanan</b>: foto paket, jadwal, harga per orang, jumlah peserta, dan total yang dihitung otomatis.',
 ],
 [
 ('Radio jadwal', 'Memilih keberangkatan. Jadwal yang kursinya habis ditampilkan "Penuh" dan tidak bisa dipilih.'),
 ('− / +', 'Mengurangi atau menambah jumlah peserta; baris data peserta dan total ikut berubah.'),
 ('Lanjut ke Pembayaran', 'Memeriksa isian. Bila ada yang salah, muncul kotak merah berisi daftar kesalahan. Bila benar, pesanan disimpan lalu halaman pindah ke checkout.'),
 ],
 'Setelah klik Pesan Sekarang, pengunjung sampai di formulir ini. Jadwal dan jumlah orang sudah terisi dari halaman sebelumnya. Mereka mengisi nama, email, WhatsApp, dan nama setiap peserta. Total harga dihitung otomatis di kanan. Kalau ada yang salah, misalnya email tidak valid, kami tampilkan daftar kesalahannya sekaligus.'),
('fig', [('d3-form-atas', 'Bagian atas formulir: langkah dan jadwal'), ('d3-form-data', 'Data pemesan dan peserta')]),
('fig', [('d3-form-error', 'Daftar kesalahan bila isian belum benar'), ('d3-form-terisi', 'Formulir yang sudah terisi benar')]),
('h2', '8.1 Aturan validasi formulir pemesanan'),
('table', ['Isian', 'Pesan bila salah'], [
 ['Nama lengkap kosong', 'Nama lengkap wajib diisi.'],
 ['Email', 'Format email tidak valid.'],
 ['WhatsApp', 'Nomor WhatsApp tidak valid (8–20 digit).'],
 ['Jadwal belum dipilih', 'Pilih salah satu jadwal keberangkatan.'],
 ['Nama peserta kosong', 'Nama peserta N wajib diisi.'],
 ['Belum centang persetujuan', 'Kamu perlu menyetujui syarat &amp; ketentuan.'],
 ['Peserta melebihi sisa kursi', 'Kuota jadwal ini tidak mencukupi untuk N peserta.'],
]),
('h2', '8.2 Simulasi kuota kursi'),
('p', 'Sisa kursi awal sesuai data jadwal. Setiap pesanan yang dibuat di browser yang sama <b>mengurangi sisa kursi</b> pada jadwal itu (disimpan di localStorage). Jika sisa nol, jadwal berubah menjadi "Penuh". Kuota ini hanya berlaku untuk browser tersebut, bukan kuota nyata lintas pengguna.'),

page('/checkout', 'Pembayaran (Checkout)',
 'Halaman pembayaran simulasi untuk pesanan yang sudah dibuat. Halaman dibuka dengan kode pesanan di alamatnya (/checkout?code=UT-...).',
 [
 '<b>Hitung mundur</b> batas waktu pembayaran (12 jam sejak pesanan dibuat).',
 '<b>Catatan simulasi</b>: "Simulasi pembayaran, data demo".',
 '<b>Metode pembayaran</b>: BCA Virtual Account (biaya Rp 4.000), Mandiri Virtual Account (Rp 4.000), QRIS (gratis), GoPay (2%), OVO (2%).',
 '<b>Ringkasan pesanan</b>: foto paket, status, jadwal, pemesan, peserta, harga per orang, biaya layanan, total, dan daftar nama peserta.',
 ],
 [
 ('Kartu metode pembayaran', 'Memilih metode. Biaya layanan langsung muncul di ringkasan dan total ikut bertambah.'),
 ('Bayar Rp ... (Simulasi)', 'Tombol baru aktif setelah metode dipilih. Setelah diklik tampil "Memproses…" sekitar 1 detik, lalu status menjadi Lunas dan halaman pindah ke invoice.'),
 ],
 'Setelah data benar, pengunjung dibawa ke halaman pembayaran. Ada hitung mundur 12 jam, seperti pembayaran sungguhan. Pengunjung memilih metode, misalnya QRIS atau Virtual Account, dan biaya layanan langsung dihitung ke total. Tombol Bayar tetap mati sampai metode dipilih. Perlu saya tegaskan, ini simulasi: tidak ada uang yang diproses.'),
('fig', [('d3-checkout-atas', 'Checkout: hitung mundur dan catatan simulasi'), ('d3-checkout-metode', 'Daftar metode pembayaran'), ('d3-checkout-dipilih', 'Metode dipilih, biaya layanan masuk total')]),
('ul', [
 'Bila batas waktu habis, timer menjadi "Waktu habis", status menjadi <b>Kedaluwarsa</b>, dan pembayaran tidak bisa dilanjutkan; pengunjung diminta membuat pesanan baru.',
 'Bila pesanan sudah lunas lalu checkout dibuka lagi, pengunjung otomatis dialihkan ke invoice.',
 'Bila kode tidak dikenal (misalnya dibuka di browser lain), tampil "Pesanan tidak ditemukan".',
]),

page('/invoice', 'Invoice',
 'Bukti pesanan berisi rincian lengkap. Dapat dibuka lagi kapan saja dengan kode pesanan, selama memakai browser yang sama.',
 [
 '<b>Kepala invoice</b>: logo, alamat, dan nomor invoice berformat INV/&lt;tahun&gt;/&lt;kode&gt;.',
 '<b>Panel status</b>: Lunas (hijau), Menunggu Pembayaran, atau Kedaluwarsa, dengan keterangan waktu.',
 '<b>Ditagihkan kepada</b>: nama, email, WhatsApp pemesan. Kolom detail: kode pesanan, tanggal, waktu bayar, metode, dan nomor referensi SIM-...',
 '<b>Tabel rincian</b>: paket, harga per orang, jumlah peserta, subtotal, biaya layanan, dan total dibayar.',
 '<b>Daftar peserta</b> dengan jenis kelamin dan nomor identitas bila diisi, serta catatan.',
 '<b>Catatan kaki</b> bahwa pembayaran bersifat simulasi dan bukan bukti pembayaran yang sah.',
 ],
 [
 ('Cetak / Simpan PDF', 'Membuka dialog cetak browser. Di sana pengunjung bisa memilih "Simpan sebagai PDF".'),
 ('Bayar sekarang', 'Hanya tampil bila status masih menunggu pembayaran; kembali ke checkout.'),
 ('Jelajahi trip lainnya', 'Menuju Open Trip.'),
 ],
 'Inilah hasil akhirnya: invoice dengan status Lunas, rincian paket, daftar peserta, dan total yang dibayar. Pengunjung bisa mencetaknya atau menyimpannya sebagai PDF. Kode pesanannya bisa dipakai membuka invoice ini lagi, selama di browser yang sama.'),
('fig', [('d3-invoice-penuh', 'Invoice dengan status Lunas')]),
('note', 'Data tersimpan di localStorage. Jika browser dibersihkan atau memakai browser lain, invoice tidak ditemukan. Kalau dosen bertanya soal ini, itu konsekuensi dari desain tanpa server dan bisa dijawab sebagai batasan yang disadari.'),
]))

# ---------------------------------------------------------------- BAB 9 TENTANG
CH.append(('Bab 9. Tentang Kami', [
page('/about', 'Tentang Kami',
 'Memperkenalkan siapa UNPAM TRIP dan apa yang ditawarkan, agar pengunjung percaya.',
 [
 '<b>Profil</b>: proyek layanan open trip mahasiswa Universitas Pamulang, Tangerang Selatan.',
 '<b>Angka ringkas</b>: 15 paket, 13 provinsi tujuan, 2.717 ulasan (demo), rating rata-rata 4,8/5.',
 '<b>Layanan</b>: Open Trip, Private Trip, Katalog Destinasi, Pemesanan Tanpa Login.',
 '<b>Nilai</b>: Transparan, Aman &amp; bertanggung jawab, Peduli lingkungan.',
 '<b>Dari memilih sampai berangkat</b>: langkah singkat alur penggunaan.',
 '<b>Hubungi kami</b>.',
 ],
 [
 ('WhatsApp', 'Membuka chat WhatsApp UNPAM TRIP.'),
 ('Lihat Trip', 'Menuju Open Trip.'),
 ('Tautan Wisata Indonesia (di teks)', 'Menuju halaman Wisata Indonesia.'),
 ],
 'Halaman ini menjelaskan latar belakang kami: proyek mahasiswa Universitas Pamulang yang ingin membuat pemesanan perjalanan kelompok sesederhana memilih paket, memilih tanggal, lalu berangkat. Di sini juga dijelaskan layanan kami dan nilai yang kami pegang. Saya juga menyebutkan terus terang bahwa seluruh data bersifat demonstrasi akademik.'),
('fig', [('d50-tentang', 'Halaman Tentang Kami')]),
]))

# ---------------------------------------------------------------- BAB 10 KONTAK
CH.append(('Bab 10. Kontak', [
page('/contact', 'Kontak Kami',
 'Tempat pengunjung bertanya. Pesan ditulis di formulir lalu diteruskan ke WhatsApp UNPAM TRIP.',
 [
 '<b>Kanal kontak</b>: email halo@unpamtrip.com, WhatsApp 0851 2360 7821, alamat Universitas Pamulang.',
 '<b>Formulir</b>: nama lengkap (wajib), email (opsional), subjek (wajib: Pertanyaan Open Trip, Private Trip, Pemesanan &amp; Pembayaran, Kerja sama, Lainnya), dan pesan (wajib, maks. 1000 karakter dengan penghitung).',
 '<b>Ajakan</b>: "Rombongan? Minta penawaran" menuju Private Trip.',
 ],
 [
 ('Kirim Pesan', 'Memeriksa isian. Jika benar, WhatsApp terbuka di tab baru dengan pesan yang sudah tersusun (nama, email, subjek, isi pesan). Pengunjung tinggal menekan kirim di WhatsApp.'),
 ('Buka WhatsApp di sini', 'Tautan cadangan bila tab WhatsApp tidak terbuka (misalnya diblokir browser).'),
 ],
 'Di halaman kontak, pengunjung mengisi formulir singkat. Setelah klik Kirim Pesan, WhatsApp terbuka dengan pesan yang sudah rapi, jadi pengunjung tidak perlu mengetik ulang. Pesan tidak disimpan di website kami.'),
('fig', [('d40-kontak', 'Halaman Kontak'), ('d41-kontak-validasi', 'Pesan kesalahan bila isian belum benar')]),
('table', ['Isian', 'Pesan bila salah'], [
 ['Nama', 'Nama lengkap wajib diisi / minimal 2 karakter'],
 ['Email (opsional)', 'Hanya diperiksa bila diisi: "Format email belum benar, contoh: nama@email.com."'],
 ['Subjek', 'Pilih subjek pesan.'],
 ['Pesan', 'Pesan wajib diisi / minimal 10 karakter'],
]),
('p', 'Validasi berjalan saat pengunjung meninggalkan kolom dan saat menekan Kirim; kolom pertama yang salah langsung difokuskan.'),
]))

# ---------------------------------------------------------------- BAB 11 ARTIKEL
CH.append(('Bab 11. Artikel', [
page('/articles', 'Daftar Artikel',
 'Kumpulan bacaan ringan seputar perjalanan agar website tidak hanya berjualan paket tetapi juga memberi manfaat.',
 [
 '8 artikel dengan label (Panduan, Inspirasi, Tips, Cerita Perjalanan), ringkasan, penulis "Redaksi UNPAM TRIP", dan tanggal.',
 'Tidak ada pencarian atau filter di halaman ini; pengunjung memilih langsung dari kartu.',
 ],
 [('Kartu artikel', 'Membuka isi artikel.')],
 'Di halaman ini ada delapan artikel, misalnya panduan Bromo untuk pemula, tips packing, dan etika snorkeling. Tujuannya membantu calon peserta mempersiapkan diri.'),
('fig', [('d52-artikel', 'Daftar artikel')]),
page('/articles/&lt;artikel&gt; (8 halaman)', 'Isi Artikel',
 'Membaca satu artikel secara utuh. Kedelapan halaman memiliki fitur yang sama.',
 [
 '<b>Bilah progres baca</b> tipis di atas layar yang memanjang sesuai seberapa jauh artikel dibaca.',
 '<b>Bagikan</b>: tombol WhatsApp, Facebook, X, dan Telegram yang membuka layanan masing-masing dengan alamat halaman artikel.',
 '<b>Salin Tautan</b>: menyalin alamat halaman, label sesaat berubah menjadi "Tersalin!".',
 '<b>Samping</b>: Artikel populer dan ajakan ke Open Trip / Destinasi. <b>Bawah</b>: Artikel terkait.',
 ],
 [
 ('Kembali ke semua artikel', 'Menuju daftar artikel.'),
 ('Lihat Open Trip / Jelajahi Destinasi', 'Menghubungkan pembaca ke paket yang relevan.'),
 ],
 'Saat membaca, ada garis kecil di atas layar yang menunjukkan sudah sejauh mana artikel dibaca. Pembaca juga bisa membagikan artikel ke WhatsApp atau media sosial, atau cukup menyalin tautannya. Di akhir artikel kami arahkan ke paket yang sesuai.'),
('fig', [('d53-artikel-detail', 'Isi artikel dengan tombol bagikan dan artikel terkait')]),
('table', ['Artikel', 'Topik'], [
 ['Panduan Menjelajahi Bromo untuk Pemula', 'Urutan perjalanan dan persiapan ke Bromo'],
 ['7 Destinasi Indonesia yang Layak Masuk Bucket List', 'Inspirasi tujuan'],
 ['Pertama Kali Ikut Open Trip? Siapkan 9 Hal Ini', 'Persiapan peserta open trip'],
 ['Panduan Packing Pendaki Pemula untuk Trip Gunung 2 Hari', 'Perlengkapan dan layering'],
 ['Panduan Liburan ke Labuan Bajo', 'Komodo, Pulau Padar, tips berkapal'],
 ['Raja Ampat, Surga Bawah Laut di Ujung Timur Nusantara', 'Cerita perjalanan'],
 ['Menghemat Anggaran Liburan Mahasiswa', 'Tips hemat'],
 ['5 Etika Snorkeling agar Terumbu Karang Tetap Lestari', 'Wisata bertanggung jawab'],
]),
]))

# ---------------------------------------------------------------- BAB 12 LAINNYA
CH.append(('Bab 12. Kebijakan dan Halaman Lainnya', [
page('/privacy-policy', 'Kebijakan Privasi',
 'Menjelaskan data apa yang dikumpulkan, untuk apa, dan bagaimana pengunjung meminta bantuan terkait datanya.',
 [
 'Daftar isi di bagian atas dan 9 pasal: ruang lingkup, data yang dikumpulkan, pemesanan tanpa akun, tujuan penggunaan, penyedia pembayaran, penyimpanan dan keamanan, cookie, hak pengguna, perubahan kebijakan.',
 'Tertulis "Diperbarui 3 November 2026".',
 ],
 [('Tautan daftar isi', 'Menuju pasal yang dipilih di halaman yang sama.')],
 'Halaman ini menjelaskan transparansi data. Poin pentingnya: pemesanan dilakukan tanpa akun, dan kami menjelaskan data apa saja yang diminta.'),
('fig', [('d54-privasi', 'Halaman Kebijakan Privasi')]),
page('/terms', 'Syarat & Ketentuan',
 'Aturan pemakaian layanan. Formulir pemesanan meminta pengunjung menyetujui ini.',
 ['Daftar isi dan delapan pasal: tentang layanan, pemesanan, harga dan pembayaran, pembatalan dan perubahan jadwal, kewajiban peserta, batasan tanggung jawab, penggunaan situs, perubahan ketentuan.'],
 [('Daftar isi', 'Menuju pasal terkait.')],
 'Ini aturan main layanan kami, dari cara memesan sampai kewajiban peserta. Pengunjung wajib mencentangnya saat memesan.'),
page('/refund-policy', 'Kebijakan Pengembalian Dana',
 'Menjelaskan kapan uang bisa dikembalikan, cara mengajukan, dan yang tidak dikembalikan.',
 ['Daftar isi dan delapan pasal: prinsip umum, keadaan yang berhak refund, pembatalan oleh peserta, pesanan belum dibayar, cara mengajukan, proses dan waktu, yang tidak dikembalikan, pertanyaan.'],
 [('Daftar isi', 'Menuju pasal terkait.')],
 'Halaman ini menjawab pertanyaan "kalau saya batal bagaimana?". Ada aturan pembatalan, cara mengajukan, serta apa yang tidak dikembalikan.'),
page('404.html', 'Halaman Tidak Ditemukan',
 'Tampil saat pengunjung membuka alamat yang tidak ada, agar tidak melihat error kosong.',
 ['Pesan "Halaman tidak ditemukan" dengan dua tombol.'],
 [('Kembali ke beranda', 'Menuju Beranda.'), ('Lihat open trip', 'Menuju Open Trip.')],
 'Kalau ada yang mengetik alamat salah, mereka tidak buntu: ada tombol kembali ke beranda atau langsung melihat open trip.'),
('fig', [('d55-404', 'Halaman 404')]),
('h2', '12.1 Lima alamat lama yang dialihkan (redirect 301)'),
('p', 'Lima alamat berikut tidak lagi punya halaman sendiri. Server langsung mengalihkan pengunjung dengan redirect permanen (301), dan kode pesanan atau kata kunci di alamat ikut terbawa. Gunanya menjaga agar alamat versi lama tetap berfungsi.'),
('table', ['Alamat lama', 'Dialihkan (301) ke'], [
 ['/paket.html', '/open-trip'],
 ['/detail.html', '/open-trip'],
 ['/pesan.html', '/open-trip'],
 ['/tentang.html', '/about'],
 ['/kontak.html', '/contact'],
]),
('h2', '12.2 Pergantian bahasa (ID / EN)'),
('ul', [
 'Klik <b>EN</b> di navbar: pilihan disimpan, halaman dimuat ulang, dan teks diganti memakai kamus terjemahan Inggris.',
 'Klik <b>ID</b> untuk kembali ke bahasa Indonesia.',
 'Pilihan bertahan saat berpindah halaman karena tersimpan di browser.',
 'Penerjemahan memakai pencocokan teks dengan kamus. Teks yang tidak ada di kamus tetap tampil dalam bahasa Indonesia. Cek dulu halaman yang akan didemokan sebelum presentasi.',
]),
('fig', [('d60-en-beranda', 'Beranda dalam bahasa Inggris'), ('d61-en-open-trip', 'Open Trip dalam bahasa Inggris'), ('d62-en-detail', 'Detail paket dalam bahasa Inggris')]),
]))

# ---------------------------------------------------------------- BAB 13 DEMO
CH.append(('Bab 13. Alur Demonstrasi (Beranda sampai Simulasi Pemesanan)', [
('p', 'Skenario ini berdurasi sekitar <b>8–9 menit</b>. Gunakan layar laptop, buka alamat website (<code>/</code>, di server lokal atau Vercel) di browser <b>yang sama</b> dari awal sampai akhir, karena pesanan disimpan di browser.'),
('h2', '13.1 Persiapan 5 menit sebelum presentasi'),
('ul', [
 'Buka website dan pastikan bahasa ID aktif.',
 'Siapkan data contoh untuk diketik: nama <i>Budi Santoso</i>, email <i>budi@example.com</i>, WhatsApp <i>081234567890</i>, peserta kedua <i>Siti Aminah</i>.',
 'Jika ingin kuota kursi segar, hapus data situs di browser (localStorage) sebelumnya.',
 'Siapkan screenshot cadangan di buku ini bila internet bermasalah.',
 'Tutup aplikasi lain agar tab WhatsApp tidak mengganggu.',
]),
('h2', '13.2 Langkah demonstrasi'),
('table', ['#', 'Yang dilakukan', 'Yang dikatakan', 'Durasi'], [
 ['1', 'Buka Beranda. Biarkan slider berganti. Klik satu thumbnail.', '"Ini beranda UNPAM TRIP. Foto destinasi berganti otomatis, dan bisa dipilih lewat gambar kecil di bawah."', '40&nbsp;dtk'],
 ['2', 'Klik tombol <b>EN</b> lalu kembali <b>ID</b>.', '"Website mendukung dua bahasa: Indonesia dan Inggris."', '20&nbsp;dtk'],
 ['3', 'Di kotak pencarian ketik <b>Bromo</b>, klik <b>Cari Trip</b>.', '"Saya cari trip Bromo, daftar langsung menyaring."', '30&nbsp;dtk'],
 ['4', 'Di Open Trip: klik <b>Atur ulang</b>, centang kategori <b>Wisata Bahari</b>, atur Urutkan ke <b>Harga Terendah</b>, klik Terapkan. Tunjukkan paginasi bila ada.', '"Bisa difilter berdasarkan kategori, provinsi, durasi, harga, dan tanggal, lalu diurutkan."', '60&nbsp;dtk'],
 ['5', 'Atur ulang, klik kartu <b>Bromo Sunrise Escape</b> (Lihat Detail).', '"Setiap paket punya halaman detail."', '15&nbsp;dtk'],
 ['6', 'Klik foto galeri (lightbox), tutup. Klik tab <b>Itinerary</b>, buka akordeon hari ke-1. Klik tab <b>FAQ</b>, <b>Ulasan</b>.', '"Ada foto, rencana per hari, fasilitas, lokasi, pertanyaan umum, dan ulasan."', '70&nbsp;dtk'],
 ['7', 'Di kartu kanan: pilih jadwal kedua, jumlah peserta <b>2 orang</b>, klik <b>Pesan Sekarang</b>.', '"Jadwal dan jumlah orang otomatis terbawa ke formulir."', '30&nbsp;dtk'],
 ['8', 'Di formulir: klik <b>Lanjut ke Pembayaran</b> dalam keadaan kosong untuk menunjukkan daftar kesalahan. Lalu isi data pemesan, dua nama peserta, centang persetujuan.', '"Kalau data salah, ditampilkan peringatan. Setelah benar, total dihitung otomatis."', '90&nbsp;dtk'],
 ['9', 'Klik <b>Lanjut ke Pembayaran</b>. Di checkout tunjuk hitung mundur dan catatan simulasi. Pilih <b>QRIS</b> (tanpa biaya) atau <b>BCA Virtual Account</b> (ada biaya Rp 4.000). Klik <b>Bayar</b>.', '"Batas bayar 12 jam. Metode dipilih, biaya layanan masuk total. Ini simulasi, tidak ada uang sungguhan."', '75&nbsp;dtk'],
 ['10', 'Di Invoice: tunjukkan status Lunas, rincian, peserta. Klik <b>Cetak / Simpan PDF</b> (lalu batalkan dialog).', '"Inilah invoice dengan kode pesanan. Bisa dicetak atau disimpan sebagai PDF."', '45&nbsp;dtk'],
 ['11', 'Klik <b>Jelajahi</b> lalu <b>Private Trip</b>, gulir ke formulir (opsional).', '"Untuk rombongan, ada Private Trip dengan formulir permintaan penawaran."', '40&nbsp;dtk'],
 ['12', 'Tutup dengan Kontak: isi singkat, klik Kirim Pesan (opsional, membuka WhatsApp).', '"Pertanyaan bisa langsung diteruskan ke WhatsApp tim."', '30&nbsp;dtk'],
]),
('fig', [('d01-beranda-hero', 'Langkah 1: Beranda'), ('d09-open-trip-filter', 'Langkah 4: Filter'), ('d13-detail-deskripsi', 'Langkah 6–7: Detail paket')]),
('fig', [('d3-form-terisi', 'Langkah 8: Formulir terisi'), ('d3-checkout-dipilih', 'Langkah 9: Metode dipilih'), ('d3-invoice-penuh', 'Langkah 10: Invoice')]),
('h2', '13.3 Jika sesuatu tidak berjalan'),
('table', ['Masalah', 'Penyebab dan solusi cepat'], [
 ['"Pesanan tidak ditemukan" di checkout/invoice', 'Browser atau jendela privat berbeda. Pesanan hanya ada di browser tempat memesan. Ulangi dari formulir.'],
 ['Jadwal tampil "Penuh"', 'Kuota simulasi sudah terpakai oleh pesanan sebelumnya. Pilih jadwal lain atau hapus data situs browser.'],
 ['Tab WhatsApp tidak terbuka', 'Diblokir pop-up. Pakai tautan "Buka WhatsApp di sini".'],
 ['Bahasa Inggris tidak berubah', 'Muat ulang halaman; cek apakah tombol EN sudah dipilih.'],
 ['Pembayaran tidak bisa dilanjutkan', 'Pesanan lebih dari 12 jam (kedaluwarsa). Buat pesanan baru.'],
]),
]))

# ---------------------------------------------------------------- BAB 14 Q&A
QA = [
 ('Website ini dibuat dengan teknologi apa?', 'HTML5, CSS3, dan JavaScript murni tanpa framework. Ikon memakai Font Awesome, huruf Plus Jakarta Sans. Halaman dihasilkan dari satu berkas data lewat skrip Python, sehingga tampilan semua halaman seragam.'),
 ('Apakah ada database dan backend?', 'Tidak. Ini website statis. Data paket tertanam di halaman, sedangkan pesanan, kuota, dan permintaan private trip disimpan di localStorage browser pengunjung.'),
 ('Apakah pembayarannya sungguhan? Memakai Midtrans?', 'Tidak. Pembayaran hanya simulasi. Meskipun di formulir ada tulisan "Midtrans Sandbox", tidak ada integrasi Midtrans di kode. Tidak ada uang dan data kartu yang diproses.'),
 ('Mengapa pesanan hilang kalau dibuka di browser lain?', 'Karena disimpan di localStorage, yang terikat pada browser. Dengan backend dan database, pesanan bisa diakses dari mana saja. Itu pengembangan lanjutan.'),
 ('Bagaimana pencarian dan filter bekerja tanpa server?', 'Semua 15 paket sudah ada di halaman. JavaScript membaca atribut data pada setiap kartu (harga, kategori, provinsi, durasi, tanggal) lalu menyembunyikan kartu yang tidak cocok. Hasil juga ditulis ke alamat halaman.'),
 ('Bagaimana pergantian bahasa bekerja?', 'Pilihan ID/EN disimpan di localStorage. Untuk EN, kamus terjemahan dimuat lalu teks halaman dicocokkan dan diganti. Teks yang tidak ada di kamus tetap berbahasa Indonesia.'),
 ('Apakah ada halaman login, admin, atau dashboard?', 'Tidak, sengaja tidak dibuat. Fokusnya sisi pengunjung dengan pemesanan sebagai tamu.'),
 ('Bagaimana validasi formulir dilakukan?', 'Dengan JavaScript di sisi browser: pemeriksaan nama kosong, format email, format nomor telepon, jumlah peserta, persetujuan, dan kuota. Pesan kesalahan ditampilkan dalam daftar atau di bawah kolom.'),
 ('Bagaimana kode pesanan dibuat dan apakah unik?', 'Delapan karakter acak dari huruf dan angka yang mudah dibaca, diberi awalan UT-. Peluang kembar sangat kecil, tetapi tidak ada pemeriksaan ke server karena tidak ada server.'),
 ('Bagaimana kuota kursi bekerja?', 'Sisa kursi awal dari data jadwal dikurangi pesanan yang dibuat di browser tersebut. Bila nol, jadwal menjadi Penuh. Ini hanya simulasi per browser.'),
 ('Apa yang terjadi bila waktu pembayaran habis?', 'Pesanan dihitung 12 jam. Setelah itu status menjadi Kedaluwarsa dan pembayaran tidak bisa dilanjutkan; pengunjung membuat pesanan baru.'),
 ('Apakah website ini responsif di ponsel?', 'Ya. Di ponsel menu menjadi hamburger, filter Open Trip menjadi panel samping, filter provinsi menjadi panel dari bawah, dan layout menyesuaikan lebar layar.'),
 ('Apa fungsi lima alamat pengalihan (redirect)?', 'Menjaga agar alamat lama (paket, detail, pesan, tentang, kontak) tetap bisa dibuka. Server mengalihkannya dengan redirect 301 ke alamat yang berlaku sekarang.'),
 ('Bagaimana aspek aksesibilitasnya?', 'Tombol penting diberi label aria, slider dan lightbox bisa dipakai dengan keyboard (panah dan Esc), dan animasi dikurangi bagi pengguna yang mengaktifkan pengaturan "kurangi gerakan".'),
 ('Bagaimana website ini dipublikasikan dan dioptimalkan?', 'Disiapkan untuk Vercel dengan pengaturan cache. Gambar memakai format WebP berbagai ukuran, CSS dan JS digabung dan diberi kode versi pada nama berkas.'),
 ('Mengapa jumlah peserta di pencarian beranda tidak menyaring hasil?', 'Isian itu belum dipakai sebagai syarat penyaringan karena kuota dicek pada tahap pemesanan. Jumlah peserta sesungguhnya dipilih di kartu pemesanan dan formulir.'),
 ('Apakah data harga dan ulasan asli?', 'Bukan. Semuanya data demonstrasi akademik, dan ini dinyatakan di footer serta halaman Tentang Kami.'),
 ('Apa rencana pengembangan selanjutnya?', 'Backend dan database agar pesanan tersimpan permanen, akun pengguna, integrasi pembayaran sungguhan, panel admin untuk mengelola paket dan jadwal, serta notifikasi email.'),
 ('Apa kelebihan website ini dibanding sekadar brosur PDF?', 'Pengunjung dapat mencari dan menyaring sendiri, melihat jadwal dan sisa kursi, menghitung total otomatis, dan memesan langsung sampai invoice.'),
 ('Apa kendala terbesar saat membuat?', 'Menjaga puluhan halaman tetap konsisten dan membuat filter, formulir, serta simulasi pembayaran berjalan tanpa server. Solusinya satu sumber data dan skrip pembuat halaman.'),
]
CH.append(('Bab 14. Kemungkinan Pertanyaan Dosen', [
 ('p', 'Jawaban di bawah sengaja dibuat singkat (2–3 kalimat) agar mudah diucapkan. Beberapa jawaban menyebut batasan website; mengakuinya dengan jelas lebih meyakinkan daripada menutupinya.'),
 ('qa', QA)]))

# ---------------------------------------------------------------- BAB 15 TIPS
CH.append(('Bab 15. Tips Presentasi dan Ringkasan Cepat', [
('h2', '15.1 Urutan presentasi yang disarankan (10–12 menit)'),
('table', ['Bagian', 'Isi', 'Waktu'], [
 ['Pembukaan', 'Apa itu UNPAM TRIP, tujuan, catatan data demo dan simulasi', '1 mnt'],
 ['Peta website', 'Tampilkan tabel peta halaman dan alur besar', '1 mnt'],
 ['Demo langsung', 'Ikuti Bab 13', '7–8 mnt'],
 ['Teknis singkat', 'HTML/CSS/JS murni, localStorage, responsif, dua bahasa', '1 mnt'],
 ['Penutup &amp; tanya jawab', 'Batasan dan rencana pengembangan', 'sisa waktu'],
]),
('h2', '15.2 Hal yang sebaiknya JANGAN dikatakan'),
('ul', [
 'Jangan menyebut pembayaran memakai Midtrans atau pembayaran nyata.',
 'Jangan menyebut ada login, akun, admin, atau dashboard.',
 'Jangan menyebut ada tombol jeda pada slider beranda.',
 'Jangan menyebut filter jumlah peserta di beranda berfungsi.',
 'Jangan menyebut data harga, rating, dan ulasan sebagai data asli.',
 'Jangan menyebut pesan kontak atau private trip diterima oleh server; keduanya diteruskan ke WhatsApp atau disimpan di browser.',
]),
('h2', '15.3 Ringkasan fitur dalam satu halaman'),
('table', ['Fitur', 'Ada di halaman', 'Cara kerja singkat'], [
 ['Slider hero', 'Beranda, Wisata Indonesia', 'Berganti otomatis, jeda saat hover/fokus/sentuh, bisa digeser'],
 ['Pencarian trip', 'Beranda, Open Trip', 'Kata kunci dan tanggal, hasil disaring di browser'],
 ['Filter &amp; urutan', 'Open Trip', 'Kategori, provinsi, durasi, harga, tanggal; 5 urutan; paginasi 9 per halaman'],
 ['Filter provinsi', 'Destinasi', 'Multi-pilih dengan kolom cari, chip, dan alamat yang bisa dibagikan'],
 ['Lightbox foto', 'Detail paket, detail destinasi', 'Layar penuh, panah, Esc'],
 ['Tab &amp; akordeon', 'Detail paket, Private Trip', 'Gulir halus ke bagian, buka-tutup isi'],
 ['Pemesanan', 'Booking', 'Jadwal, jumlah peserta, validasi, total otomatis, kuota simulasi'],
 ['Pembayaran simulasi', 'Checkout', '5 metode, biaya layanan, hitung mundur 12 jam'],
 ['Invoice', 'Invoice', 'Status, rincian, cetak/simpan PDF'],
 ['Permintaan penawaran', 'Private Trip', 'Validasi lalu disimpan lokal dengan kode PT-'],
 ['Formulir kontak', 'Kontak', 'Validasi lalu pesan dibuka di WhatsApp'],
 ['Bagikan artikel', 'Artikel', 'WhatsApp, Facebook, X, Telegram, salin tautan, progres baca'],
 ['Bahasa ID/EN', 'Semua halaman', 'Pilihan tersimpan, kamus terjemahan'],
 ['WhatsApp melayang', 'Semua halaman', 'Chat dengan pesan pembuka'],
]),
]))
