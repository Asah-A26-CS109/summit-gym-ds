# Summit Gym — Data Science Analysis

## 1. Project Overview

Proyek Data Science Summit Gym merupakan bagian dari pengembangan sistem pengelolaan membership untuk mendukung peningkatan efisiensi pengelolaan data member serta pemanfaatan data operasional dalam pengambilan keputusan.

Analisis dilakukan terhadap data membership, kunjungan, transaksi, dan produk untuk memahami perkembangan bisnis, karakteristik pelanggan, kontribusi pendapatan, risiko churn, serta potensi intervensi dini.

Hasil analisis digunakan sebagai referensi bagi tim AI Engineer (AE) dalam pengembangan model prediksi churn dan tim Full Stack (FS) dalam pengembangan sistem pengelolaan membership.

## 2. Dataset Overview

Dataset yang digunakan merupakan dataset sintetis yang dibangun berdasarkan struktur data operasional Summit Gym.

| Information | Description |
|---|---|
| Dataset Version | V2 |
| Observation Start | 1 Januari 2025 |
| Observation End | 22 November 2026 |
| Total Datasets | 9 |
| Total Records | 60.907 |
| Registered Members | 1.000 |
| Membership Periods | 3.109 |
| Total Visits | 37.413 |
| Prediction Window | H-7 sebelum membership berakhir |
| Renewal Window | H+1 hingga H+7 |

### 2.1 Dataset Information

| Dataset | Total Records | Description |
|---|---:|---|
| Pengunjung | 1.500 | Informasi pengunjung |
| Membership | 1.000 | Identitas keanggotaan |
| Riwayat Membership | 3.109 | Riwayat periode membership |
| Kunjungan | 37.413 | Riwayat aktivitas kunjungan |
| Paket | 4 | Informasi paket gym |
| Produk | 31 | Informasi produk |
| Transaksi | 8.416 | Riwayat transaksi |
| Detail Transaksi | 9.426 | Rincian pembelian produk |
| Kategori Transaksi | 8 | Klasifikasi transaksi |
| **Total** | **60.907** | |

Dokumentasi struktur kolom, tipe data, relasi antartabel, dan parameter pembangkitan dataset tersedia pada dokumentasi dataset secara terpisah.

## 3. Analysis Workflow

Tahapan analisis Data Science meliputi:

1. **Business Understanding:** identifikasi permasalahan bisnis, tujuan analisis, peran data, dan perumusan business question.
2. **Data Wrangling:** assessing, cleaning, dan validasi dataset.
3. **Data Preparation:** konversi tipe data, feature derivation, integrasi dataset, dan persiapan data analisis.
4. **Exploratory Data Analysis:** analisis deskriptif, visualisasi, dan pengujian statistik berdasarkan business question.
5. **Findings and Recommendations:** penyusunan temuan, implikasi bisnis, dan rekomendasi.
6. **Documentation and Handover:** penyediaan dokumentasi hasil analisis kepada tim AE dan FS.

## 4. Notebook Documentation

| Notebook | Description |
|---|---|
| `01_EDA_Preparation.ipynb` | Persiapan data, feature derivation, integrasi dataset, pelabelan churn untuk EDA, dan ekspor prepared dataset. |
| `02_EDA_SG.ipynb` | Analisis lima business question, visualisasi, pengujian statistik, interpretasi, dan rekomendasi. |

### 4.1 Prepared Datasets

| File | Purpose |
|---|---|
| `membership.parquet` | Analisis data keanggotaan |
| `membership_analysis.parquet` | Analisis riwayat membership dan preferensi paket |
| `member_status.parquet` | Analisis status membership pada tanggal referensi |
| `visit_analysis.parquet` | Analisis pola kunjungan |
| `transaction_analysis.parquet` | Analisis transaksi dan pendapatan |
| `product_analysis.parquet` | Analisis penjualan produk |
| `churn_analysis.parquet` | Analisis fitur dan outcome seluruh periode membership |
| `churn_labeled.parquet` | Analisis periode membership dengan outcome yang telah diketahui |

Prepared datasets digunakan untuk kebutuhan EDA dan tidak secara otomatis menggantikan dataset training dan testing yang disiapkan untuk tim AE.

## 5. Business Questions

### BQ 1 — Membership Growth and Package Preferences

Bagaimana perkembangan membership Summit Gym berdasarkan tren pendaftaran baru, perpanjangan, reaktivasi, distribusi status keanggotaan, serta preferensi paket gym selama 1 Januari 2025 hingga 22 November 2026 untuk mengevaluasi pertumbuhan bisnis dan mendukung pengelolaan membership?

### BQ 2 — Visitor Behavior and Visit Patterns

Bagaimana pola kunjungan member dan non-member berdasarkan frekuensi, durasi, serta waktu kunjungan selama 1 Januari 2025 hingga 22 November 2026 untuk memahami perilaku pelanggan dan mengoptimalkan operasional Summit Gym?

### BQ 3 — Revenue and Sales Contribution

Bagaimana kontribusi setiap jenis paket gym dan produk terhadap total pendapatan Summit Gym selama 1 Januari 2025 hingga 22 November 2026 untuk menentukan prioritas pengembangan layanan dan strategi penjualan?

### BQ 4 — Churn and Renewal Analysis

Bagaimana hubungan tingkat keaktifan, lama bergabung, riwayat perpanjangan, dan jenis paket membership dengan tingkat churn dan renewal selama 1 Januari 2025 hingga 22 November 2026 untuk mengidentifikasi karakteristik member yang berisiko churn dan menentukan strategi retensi yang tepat?

### BQ 5 — Activity Decline and Early Intervention

Bagaimana perubahan frekuensi kunjungan member pada H-28 hingga H-7 sebelum membership berakhir serta hubungannya dengan tingkat churn selama periode observasi 1 Januari 2025 hingga 22 November 2026 untuk mengidentifikasi indikasi penurunan aktivitas dan menentukan strategi intervensi dini?

## 6. Key Findings

### 6.1 Membership Growth

- Terdapat 1.000 member terdaftar dengan 3.109 periode membership.
- Riwayat membership terdiri dari 1.000 pendaftaran baru, 1.898 perpanjangan, dan 211 reaktivasi.
- Pada akhir periode observasi, terdapat 175 member dengan membership yang masih berlaku dan 825 member dengan membership kedaluwarsa.
- Pertumbuhan jumlah member terdaftar belum diikuti pertumbuhan jumlah member aktif secara proporsional.

### 6.2 Visitor Behavior

- Total kunjungan mencapai 37.413 kunjungan.
- Kunjungan member mencapai 35.913 kunjungan atau 95,99%.
- Kunjungan non-member mencapai 1.500 kunjungan atau 4,01%.
- Riwayat kunjungan dapat dimanfaatkan untuk memahami kebutuhan operasional dan mengidentifikasi tingkat keaktifan member.

### 6.3 Revenue Contribution

Total pendapatan dari transaksi pemasukan berstatus Lunas mencapai **Rp738.355.500**.

| Revenue Source | Revenue | Contribution |
|---|---:|---:|
| Membership | Rp546.000.000 | 73,95% |
| Penjualan Produk | Rp162.325.500 | 21,98% |
| Kunjungan Harian | Rp30.030.000 | 4,07% |
| **Total** | **Rp738.355.500** | **100%** |

Membership merupakan sumber pendapatan utama sehingga pengelolaan retensi member memiliki peran penting dalam mendukung keberlanjutan pendapatan.

### 6.4 Churn and Renewal

| Outcome | Total Periods | Percentage of Labeled Periods |
|---|---:|---:|
| Renewal | 1.898 | 65,40% |
| Churn | 1.004 | 34,60% |
| Total Labeled | 2.902 | 100% |
| Unknown | 207 | Excluded |

- Tingkat keaktifan rendah berkaitan dengan risiko churn yang lebih tinggi.
- Frekuensi kunjungan, recency, membership tenure, dan riwayat perpanjangan merupakan indikator yang relevan untuk dipertimbangkan dalam pengembangan model.
- Jenis paket dapat digunakan sebagai fitur pendukung.
- Pemilihan fitur perlu mempertimbangkan redundansi dan hasil evaluasi model.

### 6.5 Activity Decline and Early Intervention

- Sebanyak 1.379 periode membership (47,52%) mengalami penurunan aktivitas menjelang membership berakhir.
- Kelompok Churn mengalami penurunan total frekuensi kunjungan sebesar 16,04%, sedangkan kelompok Renewal mengalami penurunan sebesar 8,11%.
- Kelompok tanpa kunjungan pada kedua jendela observasi memiliki churn rate sebesar 87,80%.
- Penurunan aktivitas saja belum cukup untuk mengidentifikasi risiko churn secara akurat.
- Tingkat keaktifan, besarnya penurunan, dan riwayat kunjungan perlu dipertimbangkan secara bersamaan.
- Segmentasi berbasis aturan dapat digunakan sebagai baseline intervensi dini pada H-7.

Hasil visualisasi, pengujian statistik, dan interpretasi terperinci tersedia pada notebook EDA.

## 7. Business Recommendations

### 7.1 Membership Management

- Mengintegrasikan data member dalam sistem pengelolaan terpusat.
- Mempermudah proses pencarian data, pengecekan status, pendaftaran, dan perpanjangan membership.
- Melakukan pemantauan masa berlaku membership secara berkala.

### 7.2 Operational Management

- Memanfaatkan informasi frekuensi, durasi, dan waktu kunjungan untuk mendukung pengelolaan fasilitas.
- Melakukan pemantauan periode dengan aktivitas kunjungan tinggi.
- Mengevaluasi kebutuhan operasional berdasarkan pola kunjungan pelanggan.

### 7.3 Revenue and Sales

- Memprioritaskan pengelolaan membership sebagai sumber pendapatan utama.
- Mengevaluasi preferensi paket dan kontribusi pendapatan setiap layanan.
- Memanfaatkan informasi penjualan produk untuk mendukung strategi penjualan.

### 7.4 Retention and Early Intervention

- Melakukan pemantauan risiko churn sebelum membership berakhir.
- Memberikan reminder berdasarkan tingkat risiko dan karakteristik aktivitas member.
- Mengevaluasi efektivitas strategi retensi menggunakan data operasional aktual.

## 8. Recommendations for AI Engineer (AE)

### 8.1 Prediction Objective

Mengembangkan model klasifikasi untuk memprediksi kemungkinan member tidak memperpanjang membership berdasarkan informasi yang tersedia pada H-7 sebelum membership berakhir.

| Parameter | Definition |
|---|---|
| Unit of Analysis | Periode membership |
| Unique Identifier | `id_riwayat` |
| Member Identifier | `id_membership` |
| Prediction Date | H-7 |
| Outcome Date | H+7 |
| Target Variable | `churn_label` |
| Renewal | 0 |
| Churn | 1 |
| Unknown | NULL |

Reaktivasi setelah renewal window tidak mengubah label churn pada periode membership sebelumnya.

### 8.2 Recommended Features

| Feature | Description |
|---|---|
| `visit_frequency_30d` | Jumlah kunjungan dalam 30 hari terakhir hingga prediction date |
| `days_since_last_visit` | Jumlah hari sejak kunjungan terakhir |
| `membership_tenure` | Lama bergabung hingga prediction date |
| `renewal_count` | Jumlah perpanjangan sebelum periode membership yang sedang dianalisis |
| `package_type` | Jenis paket membership |

### 8.3 Additional Feature Candidates

| Feature | Description |
|---|---|
| `avg_visit_duration` | Rata-rata durasi kunjungan dalam jendela observasi 30 hari |
| `visit_rate_30d` | Frekuensi kunjungan yang dinormalisasi terhadap 30 hari observasi |
| `activity_level` | Tingkat keaktifan berdasarkan visit rate |
| `early_visit_frequency` | Frekuensi kunjungan pada H-28 hingga H-18 |
| `late_visit_frequency` | Frekuensi kunjungan pada H-17 hingga H-7 |
| `activity_change` | Persentase perubahan frekuensi kunjungan |
| `activity_change_status` | Kategori perubahan aktivitas |

Fitur tambahan perlu dievaluasi melalui feature selection dan ablation study untuk mengetahui kontribusinya terhadap performa model.

### 8.4 Activity Level Definition

| Activity Level | Visit Rate per 30 Days |
|---|---|
| Jarang Aktif | 0 hingga kurang dari 4 |
| Kurang Aktif | 4 hingga kurang dari 10 |
| Aktif | 10 hingga kurang dari 16 |
| Sangat Aktif | 16 atau lebih |

Kategori tersebut diturunkan dari data kunjungan yang teramati, bukan dari profil internal generator data sintetis.

### 8.5 Activity Change Definition

| Status | Condition |
|---|---|
| Menurun | Late frequency lebih kecil daripada early frequency |
| Meningkat | Late frequency lebih besar daripada early frequency |
| Stabil | Kedua frekuensi sama dan lebih besar dari nol |
| Tidak Ada Kunjungan | Kedua frekuensi bernilai nol |
| Unknown | Jendela observasi tidak memenuhi kriteria |

Persentase perubahan aktivitas tidak dapat dihitung apabila early visit frequency bernilai nol. Kondisi tersebut perlu ditangani secara eksplisit.

### 8.6 Data Leakage Prevention

- Seluruh fitur harus dihitung menggunakan informasi yang tersedia hingga prediction date.
- Periode dengan target Unknown tidak digunakan sebagai data supervised training.
- Kolom yang mengandung informasi outcome tidak digunakan sebagai fitur prediksi.
- Kolom yang dihitung berdasarkan tanggal referensi setelah prediction date perlu dikeluarkan atau dihitung ulang secara point-in-time.
- Metadata internal pembangkitan data sintetis tidak digunakan sebagai fitur model.

Contoh kolom yang tidak boleh digunakan langsung sebagai fitur:

| Column | Reason |
|---|---|
| `churn_label` | Target variable |
| `churn_status` | Representasi outcome |
| `next_start_date` | Informasi periode berikutnya |
| `renewal_gap_days` | Informasi perpanjangan setelah periode berakhir |
| `status_periode` | Status berdasarkan tanggal referensi dataset |
| `sisa_hari` | Dihitung berdasarkan tanggal referensi dataset |
| `lama_bergabung_hari` | Dihitung berdasarkan tanggal referensi dataset |
| `activity_profile` | Metadata internal generator |
| `renewal_probability` | Probabilitas internal generator |
| `has_pre_expiry_decline` | Metadata internal generator |

### 8.7 Model Evaluation

- Menggunakan temporal train-validation-test split.
- Memastikan outcome data training telah tersedia sebelum batas waktu pelatihan.
- Memperhatikan keberadaan beberapa periode membership dari member yang sama.
- Menggunakan baseline model sebagai pembanding.
- Mengevaluasi precision, recall, F1-score, ROC-AUC, PR-AUC, dan confusion matrix.
- Menentukan threshold klasifikasi berdasarkan data validasi.
- Mengevaluasi performa akhir menggunakan test set yang tidak digunakan dalam pengembangan model.

### 8.8 Rule-Based Baseline

| Priority | Proposed Condition |
|---|---|
| Critical | Tidak ada kunjungan pada kedua jendela observasi atau Jarang Aktif |
| High | Kurang Aktif atau penurunan aktivitas lebih dari 50% |
| Medium | Aktivitas Menurun atau Stabil yang tidak memenuhi prioritas sebelumnya |
| Low | Aktivitas Meningkat yang tidak memenuhi prioritas sebelumnya |

Aturan diterapkan secara berurutan dari Critical hingga Low.

Segmentasi ini merupakan baseline eksploratif dan perlu dievaluasi pada data pengujian terpisah. Kategori tersebut bukan hasil prediksi model machine learning.

## 9. Recommendations for Full Stack (FS)

### 9.1 Membership Management

Informasi yang direkomendasikan untuk mendukung pengelolaan membership:

| Information | Purpose |
|---|---|
| Member ID | Identifikasi member |
| Member Name | Pencarian dan identifikasi |
| Membership Package | Informasi layanan |
| Start Date | Informasi awal membership |
| Expiry Date | Pemantauan masa berlaku |
| Membership Status | Pengecekan status keanggotaan |
| Remaining Days | Informasi sisa masa aktif |
| Membership History | Riwayat keanggotaan |

### 9.2 Dashboard Information

| Indicator | Purpose |
|---|---|
| Total Registered Members | Pemantauan jumlah member |
| Active Members | Pemantauan membership aktif |
| Expiring Soon | Identifikasi membership segera berakhir |
| Expired Members | Pemantauan membership kedaluwarsa |
| New Memberships | Pemantauan pertumbuhan |
| Renewals | Pemantauan perpanjangan |
| Reactivations | Pemantauan member yang kembali |
| Total Visits | Pemantauan aktivitas pelanggan |
| Churn Rate | Pemantauan outcome membership |

Indikator tambahan terkait pendapatan, preferensi paket, dan penjualan produk dapat dipertimbangkan sesuai ruang lingkup pengembangan sistem.

### 9.3 Membership Status

| Status | Definition |
|---|---|
| Aktif | Membership berlaku dan memiliki sisa masa aktif lebih dari 7 hari |
| Segera Berakhir | Membership berlaku dan memiliki sisa masa aktif 0–7 hari |
| Kedaluwarsa | Tanggal berakhir membership telah terlewati |
| Belum Aktif | Tanggal mulai membership belum tercapai |

Status membership perlu dihitung secara dinamis berdasarkan tanggal operasional sistem, bukan menggunakan status historis dari prepared dataset.

### 9.4 Churn Prediction Integration

Informasi yang dapat dipertimbangkan dalam integrasi hasil prediksi model AE:

| Proposed Field | Description |
|---|---|
| `id_membership` | Identitas membership |
| `id_riwayat` | Identitas periode membership |
| `prediction_date` | Tanggal prediksi |
| `churn_probability` | Probabilitas churn dari model |
| `predicted_churn` | Hasil klasifikasi churn |
| `risk_level` | Kategori risiko berdasarkan aturan atau threshold yang disepakati |
| `model_version` | Versi model yang digunakan |

Struktur tersebut merupakan usulan kebutuhan integrasi, bukan API contract final. Nama field, tipe data, threshold, dan mekanisme integrasi perlu disepakati bersama tim AE dan FS.

### 9.5 Reminder and Early Intervention

| Priority | Proposed Action |
|---|---|
| Critical | Reminder personal dan pendekatan langsung |
| High | Reminder proaktif dan pemantauan aktivitas |
| Medium | Reminder perpanjangan dan pemantauan berkala |
| Low | Reminder perpanjangan reguler |

Sistem dapat mendukung penyusunan draft reminder berdasarkan karakteristik member dan hasil prediksi risiko churn.

Keputusan pengiriman reminder tetap berada pada pengelola Summit Gym sesuai mekanisme sistem yang disepakati.

## 10. Analysis Limitations

- Dataset merupakan data sintetis berdasarkan struktur data operasional Summit Gym.
- Pola yang ditemukan dipengaruhi oleh parameter pembangkitan data.
- Hasil analisis belum dapat dianggap sebagai representasi perilaku member aktual.
- Periode November 2026 tidak mencakup satu bulan penuh.
- Churn dianalisis pada tingkat periode membership, bukan individu member.
- Satu member dapat memiliki beberapa periode membership.
- Analisis pendapatan tidak mencakup analisis laba bersih dan profitabilitas secara menyeluruh.
- Hubungan statistik tidak menunjukkan hubungan sebab-akibat.
- Segmentasi risiko dan strategi intervensi memerlukan validasi menggunakan data pengujian terpisah.
- Efektivitas reminder dan peningkatan efisiensi pengelolaan membership belum dapat diukur tanpa data operasional aktual.

## 11. Reproducibility

### 11.1 Environment

Analisis dikembangkan menggunakan Python pada Google Colab.

Library yang digunakan:

- Pandas
- NumPy
- Matplotlib
- Seaborn
- SciPy
- PyArrow

### 11.2 Execution Order

1. Pastikan dataset clean V2 tersedia.
2. Jalankan `01_EDA_Preparation.ipynb`.
3. Pastikan seluruh prepared dataset berhasil dihasilkan.
4. Sesuaikan `BASE_PATH` pada notebook EDA apabila diperlukan.
5. Jalankan `02_EDA_SG.ipynb` secara berurutan menggunakan Run All.
6. Periksa konsistensi hasil agregasi, visualisasi, pengujian statistik, dan interpretasi.

### 11.3 Analysis Configuration

| Configuration | Value |
|---|---|
| `OBSERVATION_START` | 2025-01-01 |
| `OBSERVATION_END` | 2026-11-22 |
| `REFERENCE_DATE` | 2026-11-22 |
| `RENEWAL_WINDOW` | 7 days |
| `PREDICTION_WINDOW` | 7 days |
| `CHURN_CUTOFF_DATE` | 2026-11-15 |
| `EXPIRING_WINDOW` | 7 days |

Penggunaan dataset dan konfigurasi yang sama diperlukan untuk menjaga konsistensi hasil analisis.

---

**Project:** Summit Gym — Capstone Project

**Program:** Asah 2026

**Team ID:** A26-CS109

**Division:** Data Science

**Dataset Version:** V2
