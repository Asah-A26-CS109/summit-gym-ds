# SUMMIT GYM – DATASET CLEAN V2

## 1. Deskripsi Proyek

Repository ini berisi dataset Summit Gym yang telah melalui proses pembersihan data (*data cleaning*) dan disiapkan untuk mendukung analisis bisnis serta pengembangan solusi berbasis data.

Dataset digunakan untuk membantu analisis beberapa aspek operasional dan bisnis gym, antara lain:

- Membership dan riwayat membership.
- Aktivitas dan frekuensi kunjungan.
- Transaksi pemasukan dan pengeluaran.
- Penjualan produk.
- Informasi pengunjung dan paket layanan.

Data disediakan dalam format CSV agar dapat digunakan kembali oleh anggota tim, khususnya untuk kebutuhan analisis lanjutan, pengembangan dashboard, dan pemanfaatan data oleh tim lain.

## 2. Struktur Repository

Sembilan file dataset utama yang tersedia:

| No. | File | Isi |
|---|---|---|
| 1 | `pengunjung_clean_v2.csv` | Informasi pengunjung |
| 2 | `membership_clean_v2.csv` | Data pendaftaran membership |
| 3 | `paket_clean_v2.csv` | Referensi paket gym |
| 4 | `riwayat_membership_clean_v2.csv` | Riwayat periode membership |
| 5 | `kunjungan_clean_v2.csv` | Catatan kunjungan gym |
| 6 | `kategori_transaksi_clean_v2.csv` | Referensi kategori transaksi |
| 7 | `transaksi_clean_v2.csv` | Data transaksi |
| 8 | `detail_transaksi_clean_v2.csv` | Rincian item transaksi |
| 9 | `produk_clean_v2.csv` | Referensi produk |

Dokumen pendukung:
- `README.md` – panduan penggunaan repository.
- `DATA_DICTIONARY.md` – penjelasan struktur dan kolom setiap dataset.

## 3. Cakupan Data

- **Versi:** Clean V2
- **Periode data:** 1 Januari 2025–22 November 2026, berdasarkan rentang tanggal yang ditemukan pada kolom tanggal.
- **Format file:** CSV
- **Jumlah dataset:** 9
- **Encoding yang disarankan:** UTF-8

Jumlah baris pada setiap file:

| Dataset | Jumlah Baris |
|---|---:|
| pengunjung | 1.500 |
| membership | 1.000 |
| paket | 4 |
| riwayat_membership | 3.109 |
| kunjungan | 37.413 |
| kategori_transaksi | 8 |
| transaksi | 8.416 |
| detail_transaksi | 9.426 |
| produk | 31 |

## 4. Persiapan Lingkungan

Dataset dapat digunakan melalui Python, Google Colab, Jupyter Notebook, atau aplikasi pengolahan data lain yang mendukung CSV.

Library Python yang disarankan:

```python
import pandas as pd
import numpy as np
```

Jika menggunakan Google Colab, unggah file CSV ke sesi Colab atau hubungkan Google Drive terlebih dahulu. Sesuaikan lokasi file dengan folder penyimpanan yang digunakan.

## 5. Cara Membaca Dataset

Contoh membaca seluruh dataset menggunakan pandas:

```python
import pandas as pd

pengunjung = pd.read_csv("pengunjung_clean_v2.csv")
membership = pd.read_csv("membership_clean_v2.csv")
paket = pd.read_csv("paket_clean_v2.csv")
riwayat_membership = pd.read_csv("riwayat_membership_clean_v2.csv")
kunjungan = pd.read_csv("kunjungan_clean_v2.csv")
kategori_transaksi = pd.read_csv("kategori_transaksi_clean_v2.csv")
transaksi = pd.read_csv("transaksi_clean_v2.csv")
detail_transaksi = pd.read_csv("detail_transaksi_clean_v2.csv")
produk = pd.read_csv("produk_clean_v2.csv")
```

Untuk memeriksa struktur dataset:

```python
print(pengunjung.head())
print(pengunjung.info())
print(pengunjung.shape)
```

## 6. Cara Menggabungkan Dataset

Penggabungan dataset dilakukan menggunakan kolom ID yang berperan sebagai primary key dan foreign key.

### Contoh 1 – Menghubungkan membership dengan data pengunjung

```python
data_membership = membership.merge(
    pengunjung,
    on="id_pengunjung",
    how="left"
)

data_membership.head()
```

### Contoh 2 – Menghubungkan riwayat membership dengan paket

```python
data_riwayat = riwayat_membership.merge(
    paket,
    on="id_paket",
    how="left"
)

data_riwayat.head()
```

### Contoh 3 – Menghubungkan transaksi dengan kategori transaksi

```python
data_transaksi = transaksi.merge(
    kategori_transaksi,
    on="id_kategori",
    how="left"
)

data_transaksi.head()
```

### Contoh 4 – Menghubungkan detail transaksi dengan informasi produk

```python
data_penjualan_produk = detail_transaksi.merge(
    produk,
    on="id_produk",
    how="left"
)

data_penjualan_produk.head()
```

**Perhatian:** Sebelum melakukan penggabungan beberapa tabel sekaligus, periksa tingkat granularitas masing-masing dataset. Satu transaksi dapat memiliki lebih dari satu baris detail transaksi. Jika `total_transaksi` ikut terbawa ke hasil join tersebut, nilainya dapat terduplikasi dan menyebabkan total pendapatan terhitung lebih besar dari seharusnya.

## 7. Panduan Penggunaan Berdasarkan Kebutuhan Analisis

| Kebutuhan Analisis | Dataset yang Digunakan |
|---|---|
| Profil pengunjung | `pengunjung_clean_v2.csv` |
| Jumlah dan data membership | `membership_clean_v2.csv` |
| Informasi paket dan harga | `paket_clean_v2.csv` |
| Riwayat pembelian/perpanjangan membership | `riwayat_membership_clean_v2.csv` |
| Frekuensi dan pola kunjungan | `kunjungan_clean_v2.csv` |
| Klasifikasi pemasukan dan pengeluaran | `kategori_transaksi_clean_v2.csv` |
| Pendapatan dan status pembayaran | `transaksi_clean_v2.csv` |
| Penjualan berdasarkan produk dan jumlah item | `detail_transaksi_clean_v2.csv` dan `produk_clean_v2.csv` |
| Informasi produk dan stok | `produk_clean_v2.csv` |

## 8. Catatan Penting dalam Penggunaan Data

1. **Kolom ID:** Gunakan kolom ID untuk menghubungkan tabel. ID berfungsi sebagai identifier dan tidak selalu memiliki makna kuantitatif.
2. **Tanggal dan waktu:** Kolom tanggal/waktu tersimpan sebagai teks pada file CSV. Konversikan sebelum melakukan analisis berdasarkan periode.
3. **Nomor telepon:** Kolom `no_telp` sebaiknya diperlakukan sebagai teks agar tidak dianggap sebagai angka untuk operasi matematika.
4. **Missing value:** Beberapa kolom relasi pada dataset kunjungan dan transaksi memiliki nilai kosong. Pada `kunjungan`, catatan `Membership` menggunakan `id_riwayat`, sedangkan `Non-Membership` menggunakan `id_pengunjung` dan `id_paket`. Periksa `status_pengunjung` sebelum menyimpulkan bahwa nilai kosong merupakan kesalahan.
5. **Transaksi:** `id_riwayat` dan `id_kunjungan` pada tabel transaksi dapat kosong sesuai keterkaitan transaksi.
6. **Perhitungan pendapatan:** Gunakan tabel transaksi sebagai sumber nilai transaksi utama. Pastikan status pembayaran diperhatikan, terutama ketika menghitung pendapatan yang sudah terealisasi.
7. **Detail produk:** Gunakan tabel detail transaksi untuk analisis kuantitas dan subtotal penjualan produk. Jangan menjumlahkan nilai transaksi utama setelah join satu-ke-banyak tanpa menghilangkan penggandaan.
8. **Harga dan stok:** Harga pada tabel produk merupakan informasi referensi produk, sedangkan `harga_satuan` pada detail transaksi merupakan harga yang tercatat pada transaksi.

## 9. Pemeriksaan Data yang Telah Dilakukan

Pemeriksaan struktur pada sembilan file `clean_v2` menunjukkan:

| Aspek Pemeriksaan | Hasil Pemeriksaan |
|---|---|
| Struktur dan tipe data | Seluruh sembilan file dapat dibaca dan memiliki struktur kolom. |
| Missing value | Tidak ditemukan pada tujuh dataset; ditemukan pada kolom relasi tertentu di `kunjungan` dan `transaksi`. |
| Duplikasi | Tidak ditemukan duplikasi baris penuh pada masing-masing dataset. |
| Relasi antar-dataset | Nilai foreign key non-null yang diperiksa memiliki pasangan pada tabel referensi. |
| Rentang tanggal | Data tanggal yang diperiksa mencakup 1 Januari 2025–22 November 2026. |

Catatan: Hasil di atas merupakan ringkasan pemeriksaan struktur file yang disediakan. Nilai kosong pada kolom relasi perlu ditafsirkan sesuai konteks bisnis dan tidak otomatis dikategorikan sebagai kesalahan.

## 10. Rekomendasi Alur Kerja

Untuk menggunakan dataset dalam analisis atau pengembangan solusi, ikuti alur berikut:

1. Unduh atau akses sembilan file CSV dari repository.
2. Baca dataset menggunakan Python atau perangkat analisis yang digunakan.
3. Periksa kembali struktur, tipe data, dan nilai kosong sesuai kebutuhan analisis.
4. Pilih dataset yang relevan dengan pertanyaan bisnis.
5. Gabungkan dataset menggunakan kolom ID yang sesuai.
6. Lakukan analisis dan perhitungan dengan memperhatikan granularitas data.
7. Dokumentasikan hasil analisis, asumsi, dan transformasi yang dilakukan.
8. Gunakan hasil yang relevan untuk dashboard atau kebutuhan tim lain.

## 11. Dokumentasi Lebih Lanjut

Untuk penjelasan setiap kolom, tipe data, primary key, foreign key, dan relasi antartabel, lihat dokumen **`02_Data Dictionary_Dataset V2.docx`**.
