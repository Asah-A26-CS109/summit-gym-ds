# Summit Gym — Prepared Dataset

## 1. Deskripsi

Folder ini berisi dataset hasil Data Preparation proyek Summit Gym yang dikembangkan oleh Learning Path Data Science, tim Asah A26-CS109.

Dataset dihasilkan dari pengolahan Dataset Clean V2 melalui proses transformasi, integrasi antartabel, penyesuaian tipe data, dan pembentukan variabel yang dibutuhkan untuk Exploratory Data Analysis (EDA).

Pada tahap awal, hasil Data Preparation disimpan dalam format Parquet. Dataset tersebut kemudian dikonversi menjadi format CSV untuk mempermudah pengolahan data, analisis lanjutan, dan penggunaan oleh anggota tim lainnya.

Format CSV merupakan format utama yang digunakan dalam pengolahan data selanjutnya, sedangkan format Parquet dipertahankan sebagai dokumentasi hasil awal Data Preparation.

## 2. Struktur Folder

| Folder | Deskripsi |
| --- | --- |
| [csv/](./csv/) | Dataset hasil konversi Parquet ke CSV yang digunakan sebagai format utama pengolahan dan analisis data. |
| [parquet/](./parquet/) | Dataset keluaran awal dari proses Data Preparation yang dipertahankan sebagai dokumentasi hasil pengolahan. |

## 3. Daftar Prepared Dataset

| No. | Dataset CSV | Dataset Parquet | Deskripsi |
| --- | --- | --- | --- |
| 1 | [membership_prepared.csv](./csv/membership_prepared.csv) | [membership.parquet](./parquet/membership.parquet) | Dataset informasi membership dan riwayat keanggotaan. |
| 2 | [membership_analysis_prepared.csv](./csv/membership_analysis_prepared.csv) | [membership_analysis.parquet](./parquet/membership_analysis.parquet) | Dataset untuk analisis perkembangan dan karakteristik membership. |
| 3 | [member_status_prepared.csv](./csv/member_status_prepared.csv) | [member_status.parquet](./parquet/member_status.parquet) | Dataset untuk analisis status keanggotaan. |
| 4 | [visit_analysis_prepared.csv](./csv/visit_analysis_prepared.csv) | [visit_analysis.parquet](./parquet/visit_analysis.parquet) | Dataset untuk analisis aktivitas dan pola kunjungan gym. |
| 5 | [transaction_analysis_prepared.csv](./csv/transaction_analysis_prepared.csv) | [transaction_analysis.parquet](./parquet/transaction_analysis.parquet) | Dataset untuk analisis transaksi, pendapatan, dan pengeluaran. |
| 6 | [product_analysis_prepared.csv](./csv/product_analysis_prepared.csv) | [product_analysis.parquet](./parquet/product_analysis.parquet) | Dataset untuk analisis penjualan produk. |
| 7 | [churn_analysis_prepared.csv](./csv/churn_analysis_prepared.csv) | [churn_analysis.parquet](./parquet/churn_analysis.parquet) | Dataset untuk analisis churn dan renewal membership. |
| 8 | [churn_labeled_prepared.csv](./csv/churn_labeled_prepared.csv) | [churn_labeled.parquet](./parquet/churn_labeled.parquet) | Dataset dengan outcome churn dan renewal yang telah diketahui untuk kebutuhan analisis. |

## 4. Alur Pengolahan Dataset

Dataset Clean V2
→ Data Preparation
→ Prepared Dataset (Parquet)
→ Konversi ke CSV
→ Pengolahan dan Analisis Data
→ Temuan dan Rekomendasi Bisnis

## 5. Perbedaan Penggunaan Format

| Aspek | CSV | Parquet |
| --- | --- | --- |
| Fungsi | Format utama pengolahan dan analisis data | Format keluaran awal Data Preparation |
| Penggunaan | Analisis lanjutan dan handoff | Dokumentasi hasil awal pengolahan |
| Aksesibilitas | Mudah dibuka melalui berbagai perangkat pengolahan data | Memerlukan perangkat atau library yang mendukung Parquet |
| Status | Format utama | Format pendukung |

Kedua format berasal dari hasil Data Preparation yang sama dan bukan merupakan dua sumber data yang berbeda.

## 6. Panduan Penggunaan

1. Gunakan dataset pada folder csv/ untuk kebutuhan pengolahan dan analisis data selanjutnya.
2. Pilih file sesuai dengan kebutuhan analisis.
3. Gunakan Data Dictionary untuk memahami struktur, definisi kolom, dan variabel hasil transformasi.
4. Periksa tipe data, format tanggal, dan missing value setelah membaca file CSV.
5. Gunakan folder parquet/ apabila diperlukan untuk menelusuri hasil awal Data Preparation.

Seluruh prepared dataset CSV juga dapat diunduh melalui satu file berikut:

- [dataset_prepared_csv.zip](./csv/dataset_prepared_csv.zip)

## 7. Dokumentasi Pendukung

- [README Prepared Dataset CSV](./csv/README.md)
- [README Prepared Dataset Parquet](./parquet/README.md)
- [Data Dictionary Prepared Dataset EDA](../data_dictionary/03_Data%20Dicitonary_Dataset%20Prepared%20EDA.docx)
- [Data Preparation Notebook](../notebooks/04_Preparation_%28EDA%29_SG.ipynb)
- [Exploratory Data Analysis Notebook](../notebooks/05_EDA_SG.ipynb)
- [Data Validation Notebook](../notebooks/06_Validasi_Data%20Science.ipynb)
- [Dataset Clean V2](../dataset_clean_v2/)
- [Summit Gym Dataset Repository](https://github.com/Asah-A26-CS109/summit-gym-dataset)

## 8. Catatan

Prepared dataset digunakan untuk mendukung kebutuhan analisis bisnis Summit Gym dan penyediaan data bagi anggota tim lainnya.

Dataset ini tidak menggantikan dataset train dan test resmi yang telah disiapkan secara terpisah melalui tahapan data labeling dan train-test splitting.
