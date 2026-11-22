# SUMMIT GYM — DATA CLEANING GUIDELINES

## 1. STATUS DATASET SAAT INI

Dataset Summit Gym sudah melalui tahap data generation dan validasi awal.

**Hasil validasi:**
- 9 tabel berhasil terbaca.
- Validasi tipe data: 0 error.
- Validasi ENUM: 0 error.
- Validasi Primary Key (PK): lolos.
- Validasi Foreign Key (FK): lolos.

**Jumlah data awal:**

| Tabel | Jumlah Baris |
|---|---:|
| Kategori_Transaksi | 10 |
| Produk | 31 |
| Paket | 4 |
| Pengunjung | 1.500 |
| Membership | 1.000 |
| Riwayat_Membership | 1.400 |
| Kunjungan | 5.000 |
| Transaksi | 2.596 |
| Detail_Transaksi | 1.200 |
| **TOTAL** | **12.741** |

Tujuan tahap ini adalah membersihkan data yang tidak konsisten, menangani missing value, mengidentifikasi duplikasi, mendeteksi anomali, serta memastikan data sesuai dengan aturan bisnis Summit Gym.

---

# 2. TASK DATA CLEANING

## A. Missing Value Handling

**Tujuan:** Mengidentifikasi nilai kosong dan menentukan penanganan yang tepat berdasarkan fungsi kolom.

Hal yang perlu dilakukan:
1. Hitung jumlah missing value pada setiap kolom.
2. Identifikasi apakah nilai kosong memang diperbolehkan atau merupakan masalah kualitas data.
3. Tentukan metode penanganan yang sesuai.
4. Catat jumlah missing value sebelum dan sesudah cleaning.

**Fokus per tabel:**

- **Kategori_Transaksi:** periksa nama kategori dan jenis transaksi yang kosong.
- **Produk:** periksa nama produk yang kosong. Harga dan stok juga perlu diperiksa kewajarannya.
- **Paket:** periksa nama paket, durasi, satuan durasi, dan harga.
- **Pengunjung:** periksa nama, alamat, nomor telepon, dan jenis kelamin.
- **Membership:** periksa nomor kartu dan tanggal daftar.
- **Riwayat_Membership:** periksa tanggal mulai, tanggal akhir, serta relasi membership dan paket.
- **Kunjungan:** periksa kolom waktu, tanggal, dan identitas pengunjung.
- **Transaksi:** periksa kategori, total transaksi, metode pembayaran, status pembayaran, dan deskripsi.
- **Detail_Transaksi:** periksa jumlah item, harga satuan, subtotal, serta relasi transaksi dan produk.

**PENTING:** Tidak semua NULL harus diisi. Beberapa kolom memang nullable berdasarkan aturan database, seperti:
- `Kunjungan.id_pengunjung`
- `Kunjungan.id_riwayat`
- `Kunjungan.id_paket`
- `Transaksi.id_riwayat`
- `Transaksi.id_kunjungan`
- `Detail_Transaksi.id_produk`

Jangan mengisi NULL tersebut secara sembarangan.

## B. Inconsistent Data Handling

**Tujuan:** Menyeragamkan format dan penulisan data agar konsisten.

Hal yang perlu dilakukan:
1. Rapikan spasi di awal dan akhir teks.
2. Identifikasi perbedaan huruf besar dan kecil.
3. Seragamkan penulisan kategori.
4. Seragamkan format nomor telepon.
5. Periksa format tanggal dan waktu.
6. Periksa kesalahan penulisan atau karakter yang tidak semestinya.

**Fokus per tabel:**

- **Kategori_Transaksi:** konsistensi penulisan nama kategori dan jenis transaksi.
- **Produk:** konsistensi nama produk, kategori, dan spasi.
- **Paket:** konsistensi nama paket dan satuan durasi.
- **Pengunjung:** konsistensi nama, alamat, dan format nomor telepon.
- **Membership:** konsistensi nomor kartu.
- **Riwayat_Membership:** konsistensi format tanggal.
- **Kunjungan:** konsistensi status pengunjung dan format waktu.
- **Transaksi:** konsistensi metode pembayaran, status pembayaran, dan deskripsi.
- **Detail_Transaksi:** pastikan format numerik konsisten.

**ENUM yang wajib dipertahankan sesuai data dictionary:**

| Kolom | Nilai yang diperbolehkan |
|---|---|
| Pengunjung.jenis_kelamin | Wanita, Laki-Laki |
| Paket.nama_paket | Gym, Gym+Treadmill |
| Paket.satuan_durasi | Hari, Bulan |
| Kunjungan.status_pengunjung | Membership, Non-Membership |
| Produk.kategori_produk | Makanan, Minuman |
| Kategori_Transaksi.jenis_transaksi | Pengeluaran, Pemasukan |
| Transaksi.metode_pembayaran | Cash, Transfer, QRIS |
| Transaksi.status_pembayaran | Belum_Bayar, Lunas |

## C. Duplicate Data Handling

**Tujuan:** Mengidentifikasi data duplikat dan menentukan apakah duplikasi tersebut benar-benar tidak diperlukan.

Hal yang perlu dilakukan:
1. Periksa duplikasi seluruh baris.
2. Periksa duplikasi berdasarkan kolom tertentu.
3. Bedakan duplikasi yang benar-benar identik dengan data berbeda yang kebetulan memiliki nama sama.
4. Dokumentasikan data yang teridentifikasi sebagai duplikat.
5. Jangan menghapus data sebelum memastikan dampaknya terhadap relasi tabel.

**Fokus pemeriksaan:**

- **Kategori_Transaksi:** periksa nama kategori yang sama dengan perbedaan huruf besar/kecil atau spasi.
- **Produk:** periksa nama produk yang sama.
- **Pengunjung:** periksa kemungkinan nama pengunjung yang sama.
- **Membership:** periksa nomor kartu yang berulang.
- **Riwayat_Membership:** periksa kemungkinan riwayat yang tercatat ganda.
- **Kunjungan:** periksa kemungkinan pencatatan kunjungan ganda.
- **Transaksi:** periksa kode transaksi yang berulang.
- **Detail_Transaksi:** periksa detail transaksi yang terduplikasi.

**Catatan:** Nama pengunjung yang sama belum tentu duplikat karena dua orang berbeda bisa memiliki nama yang sama. Gunakan informasi lain untuk membantu verifikasi.

## D. Outlier and Anomaly Detection

**Tujuan:** Mengidentifikasi nilai yang tidak wajar atau tidak sesuai dengan aturan bisnis.

Hal yang perlu dilakukan:
1. Periksa nilai minimum dan maksimum.
2. Identifikasi nilai nol atau negatif.
3. Periksa nilai yang terlalu tinggi atau rendah.
4. Periksa ketidaksesuaian antar kolom.
5. Tentukan apakah nilai tersebut merupakan kesalahan atau kondisi yang masih mungkin terjadi.

**Fokus pemeriksaan:**

- **Produk:** harga produk nol/negatif dan stok nol/negatif.
- **Paket:** durasi dan harga paket yang tidak wajar.
- **Pengunjung:** nomor telepon dengan panjang atau format tidak sesuai.
- **Riwayat_Membership:** tanggal akhir lebih awal daripada tanggal mulai.
- **Kunjungan:** waktu check-out lebih awal daripada check-in, serta tanggal yang tidak wajar.
- **Transaksi:** total transaksi nol/negatif atau nilai yang tidak sesuai dengan detail transaksi.
- **Detail_Transaksi:** jumlah item nol/negatif, harga satuan tidak wajar, serta subtotal yang tidak sesuai perhitungan.

Gunakan aturan bisnis dan konteks data untuk menentukan penanganan. Jangan langsung menghapus outlier hanya karena nilainya jauh dari mayoritas data.

---

# 3. BUSINESS RULES VALIDATION

Selain cleaning per tabel, lakukan pemeriksaan hubungan antar tabel.

## A. Relasi Membership

- Setiap `Membership.id_pengunjung` harus merujuk ke pengunjung yang tersedia.
- Setiap `Riwayat_Membership.id_membership` harus merujuk ke membership yang tersedia.
- Setiap `Riwayat_Membership.id_paket` harus merujuk ke paket yang tersedia.
- Tanggal akhir membership harus sesuai dengan tanggal mulai dan durasi paket.

## B. Relasi Kunjungan

Periksa aturan berikut:

**Kunjungan Membership:**
- `status_pengunjung` = Membership.
- `id_riwayat` terisi.
- `id_pengunjung` dan `id_paket` NULL sesuai rancangan generator.

**Kunjungan Non-Membership:**
- `status_pengunjung` = Non-Membership.
- `id_pengunjung` dan `id_paket` terisi.
- `id_riwayat` NULL sesuai rancangan generator.

Pastikan setiap kombinasi kolom tersebut konsisten. Jangan mengubah ID untuk membuat data terlihat cocok.

## C. Relasi Transaksi

- Setiap `id_kategori` harus merujuk ke kategori transaksi yang tersedia.
- Transaksi pembayaran membership harus memiliki relasi ke riwayat membership yang sesuai.
- Transaksi kunjungan non-membership harus memiliki relasi kunjungan yang sesuai.
- Transaksi penjualan produk harus memiliki detail transaksi.
- Periksa kesesuaian kategori transaksi dengan jenis transaksi Pemasukan/Pengeluaran.

## D. Relasi Detail Transaksi

- Setiap `id_transaksi` harus merujuk ke transaksi yang tersedia.
- Setiap `id_produk` yang terisi harus merujuk ke produk yang tersedia.
- Subtotal harus sama dengan `jumlah_item × harga_satuan`.
- Total seluruh detail transaksi harus sama dengan `Transaksi.total_transaksi` untuk transaksi penjualan produk.

## E. Pemeriksaan Tambahan

Periksa juga:
- Apakah kode transaksi unik.
- Apakah jumlah item dan subtotal masuk akal.
- Apakah transaksi memiliki kategori yang sesuai.
- Apakah tanggal transaksi sesuai dengan konteks membership atau kunjungan.

Jika menemukan ketidaksesuaian relasi, dokumentasikan dan koordinasikan sebelum mengubah data.

---

# 4. ATURAN PENTING SELAMA CLEANING

1. **JANGAN mengubah nilai `id_*`.** Semua ID berhubungan dengan PK dan FK di tabel lain.
2. Jangan mengubah nama atau struktur kolom tanpa koordinasi.
3. Jangan menghapus baris hanya karena memiliki nama yang sama.
4. Jangan mengisi semua NULL secara otomatis.
5. Jangan menghapus outlier tanpa memeriksa aturan bisnis.
6. Jangan menimpa file raw.
7. Pertahankan jumlah dan konsistensi relasi data sejauh mungkin. Jika ada baris yang harus dihapus, dokumentasikan alasan dan dampaknya terhadap tabel terkait.
8. Jika menemukan masalah yang berpotensi mengubah relasi antar tabel, diskusikan terlebih dahulu.

---

# 5. OUTPUT YANG HARUS DIHASILKAN

Hasil pekerjaan cleaning:

**A. Dataset hasil cleaning**
- 9 file CSV hasil cleaning.
- Nama file menggunakan format `nama_tabel_clean.csv`.
- Satu file Excel berisi 9 sheet hasil cleaning (opsional sebagai referensi).

**B. Dokumentasi cleaning**

Buat laporan yang mencakup:

| Aspek | Sebelum Cleaning | Sesudah Cleaning |
|---|---|---|
| Missing value | Jumlah awal | Jumlah akhir |
| Inconsistent data | Jumlah kasus | Jumlah kasus tersisa |
| Duplicate data | Jumlah duplikasi | Jumlah duplikasi tersisa |
| Outlier/anomali | Jumlah temuan | Jumlah temuan tersisa |
| Business rules | Jumlah pelanggaran | Jumlah pelanggaran tersisa |

**C. Catatan perubahan**

Untuk setiap perubahan, tuliskan:
- Nama tabel dan kolom.
- Jenis masalah.
- Jumlah data terdampak.
- Metode penanganan.
- Alasan memilih metode tersebut.

**D. Validasi ulang**

Setelah cleaning selesai, lakukan:
- Validasi tipe data.
- Validasi ENUM.
- Validasi PK.
- Validasi FK.
- Validasi aturan bisnis antar tabel.
- Perbandingan jumlah data sebelum dan sesudah cleaning.

---

# 6. CATATAN UNTUK KOORDINASI

Jika menemukan masalah yang membutuhkan perubahan ID, penghapusan baris yang berhubungan dengan tabel lain, atau perubahan struktur database, jangan langsung mengambil keputusan sendiri.

Koordinasikan terlebih dahulu agar hasil cleaning tidak merusak relasi antar tabel.

**Target akhir:** Dataset Summit Gym yang bersih, konsisten, minim anomali, dan tetap mempertahankan integritas relasi database.