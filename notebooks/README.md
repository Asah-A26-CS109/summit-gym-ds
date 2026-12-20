# Summit Gym — Data Science Notebooks

## 1. Deskripsi

Folder ini berisi kumpulan Jupyter Notebook yang mendokumentasikan tahapan pengerjaan Learning Path Data Science pada proyek Summit Gym oleh tim Asah A26-CS109.

Tahapan pengerjaan mencakup identifikasi permasalahan bisnis, data wrangling, data preparation, Exploratory Data Analysis (EDA), serta validasi data untuk mendukung pengembangan dashboard analitik dan penyusunan rekomendasi bisnis.

## 2. Struktur dan Dokumentasi Notebook

| No. | Notebook / File | Deskripsi |
| --- | --- | --- |
| 1 | [00_Data_Parameters_Summit_Gym_V2.txt](./00_Data_Parameters_Summit_Gym_V2.txt) | Dokumentasi parameter, asumsi, dan aturan bisnis yang digunakan dalam penyusunan dataset sintetis Summit Gym. |
| 2 | [01_Business_Understanding.ipynb](./01_Business_Understanding.ipynb) | Identifikasi permasalahan bisnis, kebutuhan analisis, tujuan penggunaan data, dan perumusan pertanyaan bisnis. |
| 3 | [02_Data_Wrangling_Summit_Gym_(V1).ipynb](./02_Data_Wrangling_Summit_Gym_%28V1%29.ipynb) | Dokumentasi proses pengolahan dan pemeriksaan dataset versi awal (V1). |
| 4 | [03_Data_Wrangling_Summit_Gym_(V2).ipynb](./03_Data_Wrangling_Summit_Gym_%28V2%29.ipynb) | Proses pengolahan, pembersihan, dan penyesuaian dataset versi revisi (V2) berdasarkan kebutuhan analisis dan aturan bisnis. |
| 5 | [04_Preparation_(EDA)_SG.ipynb](./04_Preparation_%28EDA%29_SG.ipynb) | Integrasi, transformasi, dan persiapan dataset untuk kebutuhan Exploratory Data Analysis. |
| 6 | [05_EDA_SG.ipynb](./05_EDA_SG.ipynb) | Eksplorasi data, perhitungan indikator bisnis, visualisasi, serta penyusunan temuan dan rekomendasi bisnis. |
| 7 | [06_Validasi_Data Science.ipynb](./06_Validasi_Data%20Science.ipynb) | Pemeriksaan kualitas, konsistensi, dan kesesuaian data serta hasil pengolahan untuk mendukung kebutuhan analisis dan handoff. |

## 3. Alur Pengerjaan Data Science

Business Understanding
→ Data Wrangling V1
→ Data Wrangling V2
→ Data Preparation
→ Exploratory Data Analysis (EDA)
→ Data Validation

Hasil pengolahan dan analisis digunakan untuk mendukung pengembangan dashboard Summit Gym serta penyediaan dataset bagi anggota tim lainnya.

## 4. Cakupan Analisis

Analisis data Summit Gym mencakup beberapa aspek bisnis berikut:

- Membership dan status keanggotaan.
- Distribusi dan penggunaan paket membership.
- Frekuensi dan pola kunjungan.
- Pendapatan dan pengeluaran.
- Penjualan produk.
- Churn dan renewal membership.
- Perubahan aktivitas member.
- Temuan dan rekomendasi bisnis.

## 5. Validasi Data

Proses validasi didokumentasikan untuk memastikan kualitas dan kesesuaian data melalui pemeriksaan terhadap:

1. Struktur dan tipe data.
2. Missing value dan duplikasi.
3. Konsistensi dan relasi antar-dataset.
4. Hasil data wrangling.
5. Prepared dataset.
6. Hasil data labeling.
7. Hasil train-test splitting.
8. Kesesuaian hasil EDA dan KPI.
9. Kesiapan dataset untuk handoff.

Dokumentasi pemeriksaan tersedia pada notebook Data Validation dan dokumentasi masing-masing tahapan pengolahan data.

## 6. Petunjuk Akses dan Penggunaan

### Melalui GitHub

1. Pilih notebook yang ingin diperiksa pada tabel dokumentasi.
2. Buka file notebook untuk melihat kode, tahapan pengolahan, visualisasi, dan output yang telah tersimpan.
3. Pemeriksaan dokumentasi dapat dilakukan langsung melalui browser tanpa menjalankan kode secara lokal.

### Melalui Google Colab

1. Buka Google Colab.
2. Pilih File > Open notebook > GitHub.
3. Masukkan URL repository Summit Gym Data Science.
4. Pilih notebook yang ingin digunakan.
5. Sesuaikan sumber dan lokasi dataset apabila diperlukan.
6. Jalankan notebook sesuai urutan tahapan pengolahan data.

## 7. Dataset dan Dokumentasi Pendukung

Dataset mentah, dataset hasil cleaning, prepared dataset, hasil labeling dan splitting, Data Dictionary, serta panduan penggunaan tersedia pada repository berikut:

- [Summit Gym Dataset Repository](https://github.com/Asah-A26-CS109/summit-gym-dataset)
- [Dataset Clean V2](https://github.com/Asah-A26-CS109/summit-gym-dataset/tree/main/dataset_V2)
- [Prepared Dataset — Parquet](https://github.com/Asah-A26-CS109/summit-gym-dataset/tree/main/dataset_prepared)
- [Prepared Dataset — CSV](https://github.com/Asah-A26-CS109/summit-gym-dataset/tree/main/dataset_prepared_csv)
- [Labeling dan Splitting](https://github.com/Asah-A26-CS109/summit-gym-dataset/tree/main/labeling_splitting)

Dataset yang digunakan bersifat sintetis dan disusun berdasarkan struktur serta parameter operasional Summit Gym.

## 8. Dashboard Analitik

Hasil analisis data disajikan melalui dashboard interaktif berbasis Streamlit untuk membantu pemantauan indikator bisnis Summit Gym.

- [Dashboard Summit Gym](https://summitgymdashboard.streamlit.app/)
- [Source Code Dashboard](https://github.com/Asah-A26-CS109/summit-gym-ds/tree/main/summit_gym_dashboard)

Dashboard dapat diakses langsung melalui browser tanpa menjalankan kode secara lokal.

## 9. Batasan Pekerjaan

Cakupan pekerjaan Data Science meliputi pengolahan data, analisis data, penyusunan temuan dan rekomendasi bisnis, validasi, pengembangan dashboard analitik, serta persiapan dataset untuk kebutuhan anggota tim lainnya.

Tahapan pelatihan, tuning, dan evaluasi model machine learning tidak termasuk dalam cakupan pekerjaan Data Science pada folder ini.
