# SUMMIT GYM — RAW DATASET DUMMY README

## 1. ABOUT THIS DATASET

Data dibuat secara sintetis menggunakan Python dan Pandas dengan mempertimbangkan struktur database, relasi antar tabel, serta aturan bisnis operasional gym. Dataset ini menggambarkan aktivitas operasional Summit Gym, mulai dari data pengunjung, membership, riwayat membership, kunjungan, transaksi pembayaran, hingga penjualan produk.

## 2. DATASET OVERVIEW

Dataset terdiri dari:

- 9 file CSV yang masing-masing merepresentasikan satu tabel database.
- 1 file gabungan yang memuat kumpulan data Summit Gym.

### Jumlah data awal

| 1 | Kategori_Transaksi => 10
| 2 | Produk => 31
| 3 | Paket => 4
| 4 | Pengunjung => 1.500
| 5 | Membership => 1.000
| 6 | Riwayat_Membership => 1.400
| 7 | Kunjungan => 23.189
| 8 | Transaksi => 5.285
| 9 | Detail_Transaksi => 5.778
**TOTAL** => **38.197**

## 3. FILE DESCRIPTION

Berikut penjelasan masing-masing file dan data yang terdapat di dalamnya.

### 3.1. kategori_transaksi_raw.csv

**Fungsi:** Menyimpan daftar kategori transaksi yang digunakan dalam aktivitas keuangan Summit Gym.
Informasi yang tersedia:

- `id_kategori`: ID unik kategori transaksi.
- `nama_kategori`: Nama kategori transaksi.
- `jenis_transaksi`: Jenis transaksi, yaitu Pemasukan atau Pengeluaran.
  Contoh penggunaan:
- Mengidentifikasi transaksi pembayaran membership.
- Mengelompokkan transaksi kunjungan harian.
- Mengidentifikasi penjualan produk.
- Mengelompokkan pengeluaran operasional gym.

### 3.2. produk_raw.csv

**Fungsi:** Menyimpan informasi produk yang dijual oleh Summit Gym.
Informasi yang tersedia:

- `id_produk`: ID unik produk.
- `nama_produk`: Nama produk.
- `kategori_produk`: Kategori produk, seperti Makanan atau Minuman.
- `harga_produk`: Harga jual produk.
- `stok`: Jumlah persediaan produk.
  Contoh penggunaan:
- Menganalisis produk yang paling sering dibeli.
- Menghitung pendapatan dari penjualan produk.
- Menganalisis persediaan produk.

### 3.3. paket_raw.csv

**Fungsi:** Menyimpan daftar paket layanan gym yang tersedia.
Informasi yang tersedia:

- `id_paket`: ID unik paket.
- `nama_paket`: Nama paket, yaitu Gym atau Gym+Treadmill.
- `durasi`: Lama masa berlaku paket.
- `satuan_durasi`: Satuan durasi, yaitu Hari atau Bulan.
- `harga`: Harga paket.
  Contoh penggunaan:
- Menganalisis paket yang paling banyak digunakan.
- Membandingkan harga paket.
- Menganalisis pendapatan berdasarkan jenis paket.

### 3.4. pengunjung_raw.csv

**Fungsi:** Menyimpan informasi dasar pengunjung Summit Gym.
Informasi yang tersedia:

- `id_pengunjung`: ID unik pengunjung.
- `nama_pengunjung`: Nama pengunjung.
- `jenis_kelamin`: Jenis kelamin pengunjung.
- `alamat`: Alamat pengunjung.
- `no_telepon`: Nomor telepon pengunjung.
  Jumlah data: 1.500 pengunjung.
  Contoh penggunaan:
- Menganalisis demografi pengunjung.
- Mengidentifikasi jumlah pengunjung berdasarkan jenis kelamin.
- Menganalisis karakteristik pengunjung gym.

### 3.5. membership_raw.csv

**Fungsi:** Menyimpan data keanggotaan atau membership yang dimiliki pengunjung.
Informasi yang tersedia:

- `id_membership`: ID unik membership.
- `id_pengunjung`: ID pengunjung yang memiliki membership.
- `nomor_kartu`: Nomor kartu membership.
- `tanggal_daftar`: Tanggal pendaftaran membership.
  Jumlah data: 1.000 membership.
  Setiap membership terhubung dengan satu pengunjung melalui `id_pengunjung`.
  Contoh penggunaan:
- Mengidentifikasi jumlah anggota gym.
- Menghubungkan data pengunjung dengan keanggotaan.
- Menganalisis pendaftaran membership.

### 3.6. riwayat_membership_raw.csv

**Fungsi:** Menyimpan riwayat masa aktif membership, termasuk perpanjangan membership.
Informasi yang tersedia:

- `id_riwayat`: ID unik riwayat membership.
- `id_membership`: ID membership yang terkait.
- `id_paket`: ID paket membership yang digunakan.
- `tanggal_mulai`: Tanggal mulai masa aktif membership.
- `tanggal_akhir`: Tanggal berakhirnya masa aktif membership.
  Jumlah data: 1.400 riwayat membership.
  Jumlah riwayat lebih banyak daripada jumlah membership karena satu membership dapat memiliki lebih dari satu riwayat akibat perpanjangan.
  Contoh penggunaan:
- Menganalisis masa aktif membership.
- Mengidentifikasi perpanjangan membership.
- Menganalisis paket yang digunakan anggota.
- Menghubungkan membership dengan aktivitas kunjungan.

### 3.7. kunjungan_raw.csv

**Fungsi:** Menyimpan catatan aktivitas kunjungan pengunjung ke Summit Gym.
Informasi yang tersedia:

- `id_kunjungan`: ID unik kunjungan.
- `id_pengunjung`: ID pengunjung untuk kunjungan Non-Membership.
- `id_riwayat`: ID riwayat membership untuk kunjungan Membership.
- `id_paket`: ID paket yang digunakan untuk kunjungan Non-Membership.
- `tanggal_kunjungan`: Tanggal kunjungan.
- `jam_check_in`: Waktu pengunjung masuk.
- `jam_check_out`: Waktu pengunjung keluar.
- `nomor_loker`: Nomor loker yang digunakan.
- `status_pengunjung`: Status pengunjung, yaitu Membership atau Non-Membership.
  Jumlah data: 23.189 kunjungan.
  Terdapat dua jenis kunjungan:
  **Membership**
- Terhubung dengan `id_riwayat`.
- `id_pengunjung` dan `id_paket` bernilai NULL sesuai rancangan generator.
  **Non-Membership**
- Terhubung dengan `id_pengunjung` dan `id_paket`.
- `id_riwayat` bernilai NULL.
  Contoh penggunaan:
- Menganalisis frekuensi kunjungan.
- Mengidentifikasi jam ramai gym.
- Menganalisis aktivitas pengunjung berdasarkan status membership.
- Menganalisis pola kunjungan harian.

### 3.8. transaksi_raw.csv

**Fungsi:** Menyimpan seluruh catatan transaksi keuangan Summit Gym.
Informasi yang tersedia:

- `id_transaksi`: ID unik transaksi.
- `kode_transaksi`: Kode transaksi.
- `id_kategori`: ID kategori transaksi.
- `id_riwayat`: Relasi ke riwayat membership jika transaksi merupakan pembayaran membership.
- `id_kunjungan`: Relasi ke kunjungan jika transaksi berhubungan dengan aktivitas kunjungan.
- `total_transaksi`: Total nominal transaksi.
- `metode_pembayaran`: Metode pembayaran, yaitu Cash, Transfer, atau QRIS.
- `status_pembayaran`: Status pembayaran, yaitu Lunas atau Belum_Bayar.
- `tanggal_transaksi`: Tanggal transaksi.
- `deskripsi`: Keterangan transaksi.
  Jumlah data: 5.285 transaksi.
  Jenis transaksi yang tersedia:
- Pembayaran Membership => 1.400
- Pembayaran Kunjungan Harian => 1.500
- Penjualan Produk => 2.319
- Pengeluaran => 66
  **Aturan relasi transaksi:**
- Pembayaran Membership menggunakan `id_riwayat`.
- Pembayaran Kunjungan Harian menggunakan `id_kunjungan`.
- Penjualan Produk menggunakan `id_kunjungan`, baik untuk pengunjung Membership maupun Non-Membership.
- Pengeluaran tidak memiliki relasi ke `id_riwayat` maupun `id_kunjungan`.
  **Status pembayaran:**
- Membership dan kunjungan harian: Lunas.
- Penjualan produk: Lunas atau Belum_Bayar.
- Pengeluaran: Lunas.
  Contoh penggunaan:
- Menganalisis pendapatan gym.
- Menganalisis metode pembayaran.
- Menghitung transaksi yang belum lunas.
- Membandingkan pemasukan dan pengeluaran.
- Menganalisis penjualan produk.

### 3.9. detail_transaksi_raw.csv

**Fungsi:** Menyimpan rincian produk yang dibeli dalam setiap transaksi penjualan produk.
Informasi yang tersedia:

- `id_detail_transaksi`: ID unik detail transaksi.
- `id_transaksi`: ID transaksi yang memiliki detail tersebut.
- `id_produk`: ID produk yang dibeli.
- `jumlah_item`: Jumlah produk yang dibeli.
- `harga_satuan`: Harga produk per item.
- `subtotal`: Total harga berdasarkan jumlah item dan harga satuan.
  Jumlah data: 5.778 detail transaksi.
  Satu transaksi penjualan produk dapat memiliki 1–4 jenis produk berbeda.
  Contoh penggunaan:
- Menganalisis produk yang paling banyak terjual.
- Menghitung jumlah penjualan setiap produk.
- Mengidentifikasi nilai pembelian pelanggan.
- Menganalisis kontribusi produk terhadap pendapatan gym.

---

## 4. FILE GABUNGAN data_raw.xlsx

File ini disediakan untuk memudahkan anggota kelompok dalam melihat dan mengakses data dari seluruh tabel tanpa harus membuka file satu per satu.
**Catatan:** File gabungan merupakan alternatif akses terhadap data yang sama, bukan tabel database baru. Gunakan file tabel masing-masing ketika melakukan pengolahan data yang membutuhkan relasi dan struktur tabel asli.

## 5. DATABASE RELATIONSHIPS

Kesembilan tabel saling terhubung melalui Primary Key (PK) dan Foreign Key (FK).
Gambaran relasinya:

- `Pengunjung` → `Membership`
- `Membership` → `Riwayat_Membership`
- `Paket` → `Riwayat_Membership`
- `Riwayat_Membership` → `Kunjungan`
- `Pengunjung` → `Kunjungan`
- `Paket` → `Kunjungan`
- `Kategori_Transaksi` → `Transaksi`
- `Riwayat_Membership` → `Transaksi`
- `Kunjungan` → `Transaksi`
- `Transaksi` → `Detail_Transaksi`
- `Produk` → `Detail_Transaksi`
  **Perhatian:** Tidak semua relasi diisi pada setiap baris. Beberapa kolom FK memang bernilai NULL berdasarkan jenis data dan aturan bisnis.

## 6. INITIAL DATA VALIDATION

Hasil validasi generator:

- 9 tabel berhasil dibuat.
- Validasi tipe data berhasil.
- Validasi ENUM berhasil.
- Validasi Primary Key berhasil.
- Validasi Foreign Key berhasil.
- Validasi relasi transaksi berhasil.
- Validasi detail transaksi berhasil.
- Validasi tanggal transaksi berhasil.
- Validasi perhitungan subtotal dan total transaksi berhasil.
  **Status:** Dataset siap digunakan sebagai input untuk tahap eksplorasi dan data cleaning. Validasi awal ini bukan berarti seluruh data sudah dinyatakan bersih; pemeriksaan kualitas data tetap perlu dilakukan.

---
