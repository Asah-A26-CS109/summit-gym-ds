# Summit Gym — Data Science

**Project Team: Asah A26-CS109**  
**Learning Path: Data Science**

## 1. Project Overview

Summit Gym merupakan proyek pengembangan solusi digital untuk mendukung pengelolaan operasional dan pemantauan kinerja bisnis UMKM di bidang fitness.

Learning Path Data Science berperan dalam pengolahan, analisis, dan visualisasi data untuk menghasilkan informasi bisnis yang relevan, mendukung pengambilan keputusan, serta menyediakan dataset yang dapat dimanfaatkan oleh anggota tim lainnya.

Hasil analisis disajikan melalui dashboard interaktif berbasis Streamlit yang terintegrasi dengan aplikasi web Summit Gym.

## 2. Tujuan Proyek Data Science

- Mengidentifikasi permasalahan dan kebutuhan bisnis Summit Gym.
- Merumuskan pertanyaan bisnis yang dapat dijawab melalui analisis data.
- Melakukan pengolahan dan persiapan dataset.
- Menganalisis data untuk menghasilkan temuan dan rekomendasi bisnis.
- Mengembangkan dashboard analitik interaktif.
- Memeriksa kualitas, konsistensi, dan kesesuaian data.
- Menyediakan dataset dan dokumentasi untuk kebutuhan anggota tim lainnya.

## 3. Project Deliverables

| Deliverable | Tautan |
| --- | --- |
| Live Dashboard Summit Gym | [Akses Dashboard](https://summitgymdashboard.streamlit.app/) |
| Dashboard Source Code | [Summit Gym Dashboard](./summit_gym_dashboard/) |
| Bukti Dashboard | [Google Drive](https://drive.google.com/drive/folders/1qIeWLI2OaIBeZr3qRG3JMezzsUDWubO-?usp=share_link) |
| Data Science Notebooks | [Notebooks](./notebooks/) |
| Data Dictionary | [Data Dictionary](./data_dictionary/) |
| Dataset Repository | [Summit Gym Dataset](https://github.com/Asah-A26-CS109/summit-gym-dataset) |
| Dashboard Access Links | [Dashboard_Links.txt](./Dashboard_Links.txt) |

Dashboard telah di-deploy melalui Streamlit Community Cloud dan dapat diakses langsung melalui browser tanpa menjalankan kode secara lokal.

## 4. Repository Structure

| Folder / File | Deskripsi |
| --- | --- |
| [.devcontainer/](./.devcontainer/) | Konfigurasi lingkungan pengembangan melalui GitHub Codespaces dan Dev Containers. |
| [data_dictionary/](./data_dictionary/) | Dokumentasi struktur, definisi kolom, tipe data, dan relasi dataset. |
| [dataset_raw/](./dataset_raw/) | Dataset mentah versi awal (V1). |
| [data_raw_v2/](./data_raw_v2/) | Dataset mentah versi revisi (V2). |
| [dataset_clean_v1/](./dataset_clean_v1/) | Dataset hasil data cleaning versi awal. |
| [dataset_clean_v2/](./dataset_clean_v2/) | Dataset hasil data cleaning versi revisi. |
| [dataset_prepared/](./dataset_prepared/) | Dataset hasil Data Preparation dalam format CSV dan Parquet. |
| [labeling_spliting/](./labeling_spliting/) | Dokumentasi dan hasil data labeling serta train-test splitting. |
| [notebooks/](./notebooks/) | Notebook dokumentasi tahapan pengerjaan Data Science. |
| [summit_gym_dashboard/](./summit_gym_dashboard/) | Source code dashboard analitik berbasis Streamlit. |
| [Dashboard_Links.txt](./Dashboard_Links.txt) | Tautan akses dashboard dan dokumentasi bukti dashboard. |

## 5. Data Science Workflow

1. Business Understanding
2. Data Collection and Understanding
3. Data Wrangling V1 dan V2
4. Data Preparation
5. Exploratory Data Analysis (EDA)
6. Business Insights and Recommendations
7. Dashboard Development and Deployment
8. Data Validation
9. Dataset Handoff

Tahapan data labeling dan train-test splitting juga dilakukan sebagai bagian dari persiapan dataset untuk kebutuhan AI Engineer.

## 6. Notebook Documentation

| No. | Notebook / Dokumen | Deskripsi |
| --- | --- | --- |
| 1 | [00_Data_Parameters_Summit_Gym_V2.txt](./notebooks/00_Data_Parameters_Summit_Gym_V2.txt) | Parameter dan aturan bisnis penyusunan dataset sintetis V2. |
| 2 | [01_Business_Understanding.ipynb](./notebooks/01_Business_Understanding.ipynb) | Identifikasi permasalahan, kebutuhan bisnis, dan pertanyaan analisis. |
| 3 | [02_Data_Wrangling_Summit_Gym_(V1).ipynb](./notebooks/02_Data_Wrangling_Summit_Gym_%28V1%29.ipynb) | Pengolahan dataset versi awal. |
| 4 | [03_Data_Wrangling_Summit_Gym_(V2).ipynb](./notebooks/03_Data_Wrangling_Summit_Gym_%28V2%29.ipynb) | Pengolahan dan pembersihan dataset versi revisi. |
| 5 | [04_Preparation_(EDA)_SG.ipynb](./notebooks/04_Preparation_%28EDA%29_SG.ipynb) | Integrasi, transformasi, dan persiapan dataset untuk EDA. |
| 6 | [05_EDA_SG.ipynb](./notebooks/05_EDA_SG.ipynb) | Analisis data, visualisasi, temuan, dan rekomendasi bisnis. |
| 7 | [06_Validasi_Data Science.ipynb](./notebooks/06_Validasi_Data%20Science.ipynb) | Dokumentasi pemeriksaan kualitas dan konsistensi data serta hasil pengolahan. |

## 7. Dataset Overview

Dataset yang digunakan bersifat sintetis dan disusun berdasarkan struktur serta parameter operasional Summit Gym.

Dataset Clean V2 terdiri dari sembilan tabel utama dengan cakupan tanggal data yang terdokumentasi mulai 1 Januari 2025 hingga 22 November 2026.

| Dataset | Jumlah Baris | Jumlah Kolom |
| --- | ---: | ---: |
| pengunjung | 1.500 | 5 |
| membership | 1.000 | 4 |
| paket | 4 | 5 |
| riwayat_membership | 3.109 | 6 |
| kunjungan | 37.413 | 9 |
| kategori_transaksi | 8 | 3 |
| transaksi | 8.416 | 10 |
| detail_transaksi | 9.426 | 6 |
| produk | 31 | 5 |

### Prepared Dataset

Hasil Data Preparation pada tahap awal disimpan dalam format Parquet, kemudian dikonversi menjadi CSV untuk mempermudah pengolahan dan penggunaan data.

Format CSV merupakan format utama yang digunakan untuk pengolahan dan analisis lanjutan, sedangkan format Parquet dipertahankan sebagai dokumentasi hasil awal Data Preparation.

- [Prepared Dataset CSV](./dataset_prepared/csv/)
- [Prepared Dataset Parquet](./dataset_prepared/parquet/)

### Data Labeling and Splitting

Data labeling dilakukan berdasarkan outcome churn dan renewal pada setiap periode membership.

Dataset berlabel kemudian dibagi menjadi train dan test, sedangkan data dengan outcome yang belum diketahui disimpan secara terpisah.

Hasil pengolahan tersebut disediakan untuk kebutuhan handoff kepada AI Engineer.

## 8. Dashboard Analytics

Dashboard Summit Gym dikembangkan untuk menyajikan indikator bisnis dalam bentuk visualisasi interaktif.

| Halaman | Fokus Analisis |
| --- | --- |
| Overview | Ringkasan indikator utama bisnis Summit Gym. |
| Membership | Keanggotaan, status member, dan paket membership. |
| Kunjungan | Jumlah, frekuensi, dan pola kunjungan. |
| Pendapatan | Pendapatan dan perkembangan transaksi bisnis. |
| Churn & Renewal | Analisis churn dan perpanjangan membership. |
| Perubahan Aktivitas | Perubahan pola aktivitas member. |

**Live Dashboard:**  
https://summitgymdashboard.streamlit.app/

Dashboard dapat digunakan melalui browser secara langsung maupun melalui menu analitik pada aplikasi web Summit Gym.

## 9. Data Validation

Validasi dilakukan untuk memeriksa kualitas, konsistensi, dan kesesuaian data serta hasil pengolahan.

Cakupan pemeriksaan meliputi:

1. Struktur dan tipe data.
2. Missing value dan duplikasi.
3. Konsistensi dan relasi antar-dataset.
4. Hasil data wrangling.
5. Prepared dataset.
6. Hasil data labeling.
7. Hasil train-test splitting.
8. Kesesuaian hasil EDA dan KPI.
9. Kesiapan dataset untuk handoff.

Dokumentasi hasil pemeriksaan tersedia pada [Data Validation Notebook](./notebooks/06_Validasi_Data%20Science.ipynb) dan dokumentasi tahapan pengolahan terkait.

## 10. Learning Path Evidence

Bagian ini menyediakan panduan lokasi bukti pengerjaan Learning Path Data Science.

| Aspek Pengerjaan | Lokasi Bukti |
| --- | --- |
| Identifikasi dan analisis permasalahan UMKM | [Business Understanding](./notebooks/01_Business_Understanding.ipynb) |
| Perumusan pertanyaan bisnis | [Business Understanding](./notebooks/01_Business_Understanding.ipynb) |
| Pengolahan data | [Data Wrangling V1](./notebooks/02_Data_Wrangling_Summit_Gym_%28V1%29.ipynb) dan [Data Wrangling V2](./notebooks/03_Data_Wrangling_Summit_Gym_%28V2%29.ipynb) |
| Data Preparation | [Preparation Notebook](./notebooks/04_Preparation_%28EDA%29_SG.ipynb) |
| Analisis data untuk menjawab pertanyaan bisnis | [EDA Notebook](./notebooks/05_EDA_SG.ipynb) |
| Temuan dan rekomendasi bisnis | [EDA Notebook](./notebooks/05_EDA_SG.ipynb) |
| Penyediaan dataset dan dokumentasi penggunaan | [Dataset Repository](https://github.com/Asah-A26-CS109/summit-gym-dataset) dan [Data Dictionary](./data_dictionary/) |
| Validasi kualitas dan konsistensi data | [Data Validation Notebook](./notebooks/06_Validasi_Data%20Science.ipynb) |
| Data labeling dan train-test splitting | [Labeling and Splitting](./labeling_spliting/) |
| Pengembangan visualisasi dan dashboard | [Dashboard Source Code](./summit_gym_dashboard/) |
| Deployment dashboard | [Live Dashboard](https://summitgymdashboard.streamlit.app/) |
| Dokumentasi bukti dashboard | [Dashboard Evidence](https://drive.google.com/drive/folders/1qIeWLI2OaIBeZr3qRG3JMezzsUDWubO-?usp=share_link) |

## 11. Technologies and Tools

- Python
- Pandas
- NumPy
- Jupyter Notebook
- Google Colab
- Streamlit
- Streamlit Community Cloud
- GitHub

## 12. Access Guide

### Mengakses Dokumentasi

1. Pilih folder atau notebook sesuai kebutuhan pemeriksaan.
2. Baca README pada masing-masing folder.
3. Gunakan Data Dictionary untuk memahami struktur dataset.
4. Periksa notebook untuk melihat proses, kode, visualisasi, dan hasil pengolahan yang tersimpan.

### Mengakses Dataset

Dataset dapat diunduh melalui folder yang tersedia pada repository ini atau melalui repository Summit Gym Dataset.

### Mengakses Dashboard

Buka tautan dashboard online melalui browser, kemudian pilih halaman analisis dan gunakan filter yang tersedia.

Tidak diperlukan instalasi maupun eksekusi kode secara lokal untuk mengakses dashboard yang telah di-deploy.

## 13. Related Repository

[Summit Gym Dataset Repository](https://github.com/Asah-A26-CS109/summit-gym-dataset)

Repository tersebut berisi dataset mentah, dataset hasil cleaning, prepared dataset, hasil labeling dan splitting, serta dokumentasi penggunaan dataset.

## 14. Scope of Work

Cakupan Learning Path Data Science pada proyek Summit Gym meliputi Business Understanding, Data Wrangling, Data Preparation, Exploratory Data Analysis, Business Insights and Recommendations, Dashboard Development, Data Validation, serta Dataset Handoff.

Tahapan pelatihan, tuning, dan evaluasi model machine learning tidak termasuk dalam cakupan pekerjaan Learning Path Data Science pada repository ini dikarekanan waktu yang terbatas.
