# Summit Gym — Raw Dataset V1

## 1. Deskripsi

Folder ini berisi dataset mentah versi awal (V1) proyek Summit Gym yang digunakan oleh Learning Path Data Science, tim Asah A26-CS109.

Dataset bersifat sintetis dan disusun berdasarkan struktur serta kebutuhan data operasional Summit Gym untuk mendukung proses pengolahan dan analisis data.

Dataset pada folder ini merupakan data sumber sebelum melalui tahapan data cleaning dan data preparation.

## 2. Struktur Dataset

Dataset tersedia dalam format XLSX dan CSV, dengan sembilan file CSV yang merepresentasikan tabel data operasional Summit Gym.

| No. | Nama File | Deskripsi |
| --- | --- | --- |
| 1 | [data_raw.xlsx](./data_raw.xlsx) | Dataset mentah dalam format Microsoft Excel. |
| 2 | [pengunjung_raw.csv](./pengunjung_raw.csv) | Data informasi pengunjung gym. |
| 3 | [membership_raw.csv](./membership_raw.csv) | Data keanggotaan gym. |
| 4 | [paket_raw.csv](./paket_raw.csv) | Informasi paket dan layanan gym. |
| 5 | [riwayat_membership_raw.csv](./riwayat_membership_raw.csv) | Data riwayat periode membership. |
| 6 | [kunjungan_raw.csv](./kunjungan_raw.csv) | Data aktivitas kunjungan gym. |
| 7 | [kategori_transaksi_raw.csv](./kategori_transaksi_raw.csv) | Data referensi kategori transaksi. |
| 8 | [transaksi_raw.csv](./transaksi_raw.csv) | Data transaksi operasional gym. |
| 9 | [detail_transaksi_raw.csv](./detail_transaksi_raw.csv) | Data rincian item dalam transaksi. |
| 10 | [produk_raw.csv](./produk_raw.csv) | Data informasi produk yang tersedia di gym. |

## 3. Tujuan Penggunaan Dataset

Dataset mentah V1 digunakan untuk:

- Melakukan identifikasi dan pemeriksaan awal terhadap struktur data.
- Memahami karakteristik, atribut, dan relasi antar-dataset.
- Mengidentifikasi missing value, duplikasi, serta potensi inkonsistensi data.
- Mendukung proses data wrangling versi awal.
- Menjadi referensi dalam pengembangan dan penyempurnaan dataset versi berikutnya.

## 4. Karakteristik Dataset

| Aspek | Keterangan |
| --- | --- |
| Versi dataset | V1 |
| Jenis data | Data sintetis |
| Tahapan pengolahan | Raw data |
| Format file | XLSX dan CSV |
| Jumlah file CSV | 9 file |
| Jumlah file XLSX | 1 file |

## 5. Panduan Penggunaan

1. Pilih dan unduh file dataset sesuai kebutuhan.
2. Gunakan Data Dictionary Dataset V1 untuk memahami struktur dan definisi kolom.
3. Buka dataset menggunakan Google Colab, Jupyter Notebook, Microsoft Excel, atau perangkat pengolahan data lainnya.
4. Lakukan pemeriksaan struktur, tipe data, missing value, duplikasi, dan konsistensi data sebelum digunakan untuk analisis.
5. Simpan hasil pengolahan pada folder terpisah tanpa menimpa dataset mentah.

## 6. Dokumentasi Pengolahan Data

Proses pengolahan dataset mentah V1 didokumentasikan dalam notebook berikut:

- [Data Wrangling Summit Gym V1](../notebooks/02_Data_Wrangling_Summit_Gym_%28V1%29.ipynb)
- [Dataset Clean V1](../dataset_clean_v1/)
- [Data Dictionary Dataset V1](../data_dictionary/01_Data%20Dictionary_Dataset%20V1.docx)

## 7. Dataset Versi Berikutnya

Dataset V1 dipertahankan sebagai referensi dan dokumentasi tahapan awal pengembangan data.

Untuk kebutuhan pengolahan dan analisis lanjutan, gunakan dataset versi revisi (V2) yang tersedia pada:

- [Raw Dataset V2](../data_raw_v2/)
- [Clean Dataset V2](../dataset_clean_v2/)
- [Summit Gym Dataset Repository](https://github.com/Asah-A26-CS109/summit-gym-dataset)

## 8. Catatan

Dataset mentah V1 merupakan data sumber yang belum melalui proses pembersihan secara menyeluruh. Oleh karena itu, dataset perlu melalui pemeriksaan dan pengolahan lebih lanjut sebelum digunakan dalam analisis bisnis atau pengembangan dashboard.
