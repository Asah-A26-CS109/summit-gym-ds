# Dataset Usage Guide – Summit Gym

**Project:** Capstone Project ASAH 2026  
**Team ID:** A26-CS109  
**Prepared by:** Data Science Team (DS)  
**Target Users:** Full-Stack (FS) & AI Engineer (AE)

## 1. Dataset Overview

Dataset Summit Gym merupakan kumpulan data yang disusun untuk mendukung pengembangan sistem pengelolaan membership, pencatatan kunjungan, pengelolaan transaksi, visualisasi data, serta pengembangan model machine learning.

Dataset telah melalui tahapan data wrangling dan data validation sebelum disediakan kepada anggota tim lainnya.

## 2. Data Source

Dataset yang digunakan merupakan data sintetis (*synthetic data*) yang dibuat berdasarkan struktur dan atribut data yang diberikan oleh pihak UMKM.

Data tersebut disusun untuk menyimulasikan aktivitas operasional gym tanpa menggunakan informasi pribadi pelanggan yang sebenarnya.

## 3. Dataset Structure

Dataset Summit Gym terdiri dari sembilan tabel yang saling berhubungan dengan total 38.195 baris data yang telah melalui tahapan data wrangling dan data validation.

| No. | Dataset | Deskripsi | Jumlah Baris |
|---|---|---|---:|
| 1 | Produk | Informasi produk tambahan yang dijual oleh gym. | 31 |
| 2 | Paket | Informasi jenis paket dan harga layanan gym. | 4 |
| 3 | Pengunjung | Informasi identitas pengunjung gym. | 1.500 |
| 4 | Membership | Informasi keanggotaan pelanggan gym. | 1.000 |
| 5 | Riwayat Membership | Riwayat periode keanggotaan pelanggan gym. | 1.400 |
| 6 | Kunjungan | Riwayat aktivitas kunjungan pengunjung gym. | 23.189 |
| 7 | Kategori Transaksi | Informasi kategori dan jenis transaksi keuangan gym. | 8 |
| 8 | Transaksi | Informasi transaksi pemasukan dan pengeluaran gym. | 5.285 |
| 9 | Detail Transaksi | Rincian transaksi penjualan produk, termasuk jumlah item, harga satuan, dan subtotal. | 5.778 |
| | **Total** | | **38.195** |

Setiap dataset memiliki fungsi yang berbeda dan dapat diintegrasikan berdasarkan relasi antar-tabel yang telah ditentukan dalam data dictionary.

## 4. Data Dictionary

Data dictionary disediakan sebagai referensi untuk memahami struktur masing-masing dataset, meliputi:

- Nama tabel dan kolom.
- Deskripsi atribut.
- Tipe data.
- Primary key (PK).
- Foreign key (FK).
- Ketentuan dan batasan nilai data.

Seluruh anggota tim diharapkan menggunakan data dictionary sebagai acuan untuk menjaga konsistensi struktur data selama pengembangan sistem.

**Data Dictionary:** [Masukkan tautan data dictionary]

## 5. Dataset Access

Dataset dapat diakses melalui repository GitHub berikut:

https://github.com/Asah-A26-CS109/summit-gym-dataset.git

Gunakan dataset yang telah melalui proses data cleaning dan data wrangling (*clean dataset*), bukan dataset mentah (*raw dataset*).

Pastikan menggunakan versi dataset terbaru yang telah disediakan oleh tim Data Science.

## 6. Dataset Usage

### 6.1. Penggunaan untuk Tim Full-Stack (FS)

Dataset dapat digunakan sebagai referensi dan data awal dalam pengembangan database serta fitur aplikasi web.

Panduan penggunaan:

1. Unduh clean dataset dari repository yang telah disediakan.
2. Pelajari struktur tabel dan tipe data berdasarkan data dictionary.
3. Buat tabel database sesuai struktur dan relasi yang telah disepakati.
4. Impor dataset ke dalam database dengan memperhatikan urutan dependensi antar-tabel.
5. Pastikan primary key dan foreign key tetap konsisten.
6. Gunakan dataset untuk pengembangan dan pengujian fitur aplikasi.

Dataset dapat mendukung pengembangan fitur seperti:

- Pengelolaan data pengunjung.
- Pendaftaran dan perpanjangan membership.
- Pemantauan status membership.
- Pencatatan kunjungan.
- Pengelolaan paket dan produk.
- Pencatatan transaksi keuangan.
- Penyajian dashboard operasional.

### 6.2. Penggunaan untuk Tim AI Engineer (AE)

Dataset dapat digunakan sebagai sumber data untuk pengembangan model.

Panduan penggunaan:

1. Unduh clean dataset yang telah disediakan.
2. Identifikasi tabel dan atribut yang relevan dengan kebutuhan model.
3. Gabungkan dataset berdasarkan primary key dan foreign key yang sesuai.
4. Lakukan feature engineering berdasarkan kebutuhan model.
5. Tentukan target atau label prediksi berdasarkan riwayat membership.
6. Lakukan preprocessing tambahan apabila diperlukan.
7. Gunakan data untuk pelatihan, validasi, dan pengujian model.

Dataset yang berpotensi digunakan antara lain:

| Dataset | Potensi Penggunaan |
|---|---|
| Pengunjung | Karakteristik pelanggan. |
| Membership | Informasi keanggotaan pelanggan. |
| Riwayat Membership | Riwayat perpanjangan keanggotaan. |
| Kunjungan | Frekuensi dan pola kunjungan pelanggan. |
| Paket | Jenis layanan yang digunakan pelanggan. |
| Transaksi | Riwayat aktivitas pembayaran pelanggan. |

Dalam pengembangan model, pastikan fitur yang digunakan hanya berasal dari informasi yang tersedia sebelum waktu prediksi untuk menghindari *data leakage*.

## 7. Data Quality and Validation

Sebelum didistribusikan, dataset telah melalui pemeriksaan kualitas data yang mencakup:

- Pemeriksaan missing value.
- Pemeriksaan duplikasi data.
- Validasi tipe dan format data.
- Standardisasi nilai atribut.
- Validasi primary key dan foreign key.
- Pemeriksaan konsistensi antar-dataset.

Apabila ditemukan ketidaksesuaian atau kebutuhan perubahan struktur data, anggota tim dapat berkoordinasi dengan tim Data Science.

## 8. Data Limitations

Dataset memiliki beberapa batasan penggunaan:

- Dataset merupakan data sintetis (data dummy), bukan data operasional aktual UMKM.
- Distribusi dan pola data belum tentu sepenuhnya merepresentasikan kondisi bisnis yang sebenarnya.
- Hasil analisis merupakan hasil simulasi.
- Dataset digunakan untuk kebutuhan pengembangan, pengujian, dan demonstrasi sistem dalam lingkup capstone project.

## 9. Data Maintenance and Coordination

Untuk menjaga konsistensi data selama pengembangan proyek, setiap perubahan terhadap struktur tabel, atribut, tipe data, maupun relasi antar-tabel perlu dikoordinasikan dengan tim Data Science.

Tim Full-Stack dan AI Engineer diharapkan menggunakan versi dataset dan data dictionary yang sama agar tidak terjadi ketidaksesuaian selama proses integrasi sistem.
