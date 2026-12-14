# Prepared Dataset — Exploratory Data Analysis (EDA)

**Summit Gym | Asah 2026 | A26-CS109 | Data Science**

## 1. Overview

Folder `dataset_prepared` berisi delapan dataset berformat Apache Parquet yang disiapkan dari sembilan dataset clean V2 Summit Gym untuk kebutuhan Exploratory Data Analysis (EDA). Data telah melalui konversi tipe data, derivasi fitur, integrasi antartabel, dan persiapan label churn untuk analisis.

Dataset bersifat sintetis berdasarkan struktur data operasional Summit Gym. Prepared dataset merupakan hasil pengolahan untuk EDA, bukan pengganti dataset sumber maupun dataset training dan testing resmi tim AI Engineer (AE).

## 2. Dataset Information

| File | Rows | Columns | Unit of Analysis | Identifier |
|---|---:|---:|---|---|
| `membership.parquet` | 1.000 | 6 | Member | `id_membership` |
| `membership_analysis.parquet` | 3.109 | 21 | Periode membership | `id_riwayat` |
| `member_status.parquet` | 1.000 | 21 | Status terakhir per member | `id_membership` |
| `visit_analysis.parquet` | 37.413 | 21 | Kunjungan | `id_kunjungan` |
| `transaction_analysis.parquet` | 8.416 | 15 | Transaksi | `id_transaksi` |
| `product_analysis.parquet` | 9.426 | 13 | Detail transaksi produk | `id_detail_transaksi` |
| `churn_analysis.parquet` | 3.109 | 41 | Periode membership | `id_riwayat` |
| `churn_labeled.parquet` | 2.902 | 41 | Periode membership dengan outcome lengkap | `id_riwayat` |

Jumlah baris dan kolom di atas diperiksa dari metadata delapan file Parquet. Dataset saling beririsan sehingga jumlah baris antardataset tidak boleh dijumlahkan sebagai jumlah observasi unik.

## 3. Observation and Analysis Configuration

| Parameter | Value |
|---|---|
| Dataset version | V2 |
| Observation start | 2025-01-01 |
| Observation end / reference date | 2026-11-22 |
| Prediction window | H-7 |
| Renewal window | H+1 sampai H+7 |
| Churn cutoff date | 2026-11-15 |
| Expiring window | 7 hari |
| Early activity window | H-28 sampai H-18 (11 hari) |
| Late activity window | H-17 sampai H-7 (11 hari) |

H adalah tanggal berakhirnya periode membership. November 2026 merupakan bulan observasi parsial.

## 4. Dataset Description

| Dataset | Sumber dan fungsi | Business Question |
|---|---|---|
| `membership` | Data membership dengan bulan pendaftaran dan lama bergabung. | BQ 1 |
| `membership_analysis` | Integrasi riwayat membership, membership, gender pengunjung, dan paket untuk analisis pertumbuhan, perpanjangan, reaktivasi, dan preferensi paket. | BQ 1 |
| `member_status` | Periode terakhir yang telah dimulai untuk setiap member; status dihitung pada tanggal referensi. | BQ 1 |
| `visit_analysis` | Integrasi kunjungan dengan identitas member/pengunjung dan paket, dilengkapi durasi serta kategori waktu. | BQ 2 |
| `transaction_analysis` | Integrasi transaksi, kategori transaksi, dan informasi paket yang relevan. | BQ 3 |
| `product_analysis` | Integrasi detail transaksi, produk, dan informasi pembayaran transaksi. | BQ 3 |
| `churn_analysis` | Seluruh periode membership beserta fitur aktivitas dan outcome, termasuk outcome Unknown. | BQ 4–5 |
| `churn_labeled` | Subset churn_analysis dengan label diketahui dan tanggal akhir tidak melewati churn cutoff. | BQ 4–5 |

## 5. Key Derived Features

### 5.1 Membership and Visit Features

| Column | Definition |
|---|---|
| `bulan_daftar`, `bulan_mulai` | Bulan pendaftaran dan awal periode membership |
| `lama_bergabung_hari` | Selisih tanggal referensi dan tanggal daftar |
| `durasi_membership_hari` | Durasi periode dalam hari, termasuk tanggal mulai dan akhir |
| `sisa_hari` | Selisih tanggal akhir dan tanggal referensi |
| `status_periode`, `status_member` | Status membership pada tanggal referensi |
| `nama_paket_lengkap` | Nama paket, durasi, dan satuan durasi |
| `durasi_kunjungan_menit` | Selisih check-out dan check-in dalam menit |
| `bulan_kunjungan`, `hari_kunjungan`, `jam_kunjungan` | Atribut waktu kunjungan |
| `kategori_waktu` | Pagi (05–<10), Siang (10–<14), Sore (14–<18), Malam (18–<22) |
| `bulan_transaksi` | Bulan transaksi |

### 5.2 Churn Features and Labels

| Column | Definition |
|---|---|
| `prediction_date` | Tanggal akhir dikurangi 7 hari |
| `next_start_date` | Tanggal mulai periode berikutnya |
| `renewal_gap_days` | Jeda antara akhir periode dan awal periode berikutnya |
| `outcome_date` | Tanggal akhir ditambah 7 hari |
| `churn_label`, `churn_status` | Label numerik dan kategori outcome |
| `membership_tenure` | Lama bergabung dalam hari hingga prediction date |
| `is_renewal` | Indikator bahwa periode saat ini merupakan perpanjangan |
| `renewal_count` | Jumlah perpanjangan sebelum periode saat ini, tidak termasuk periode saat ini |
| `package_type` | Nama paket membership lengkap |
| `visit_frequency_30d` | Jumlah kunjungan member dalam jendela 30 hari hingga prediction date |
| `days_since_last_visit` | Hari sejak kunjungan terakhir hingga prediction date |
| `avg_visit_duration` | Rata-rata durasi kunjungan dalam jendela 30 hari (menit) |
| `observed_days_30d` | Jumlah hari yang dapat diamati dalam jendela 30 hari sejak pendaftaran dan awal observasi |
| `visit_rate_30d` | Frekuensi kunjungan / observed days × 30 |
| `activity_level` | Kategori tingkat keaktifan berdasarkan visit rate |
| `early_visit_frequency` | Jumlah kunjungan periode saat ini pada H-28 sampai H-18 |
| `late_visit_frequency` | Jumlah kunjungan periode saat ini pada H-17 sampai H-7 |
| `activity_change` | (Late − Early) / Early × 100% |
| `activity_change_status` | Menurun, Meningkat, Stabil, Tidak Ada Kunjungan, atau Unknown |

### 5.3 Activity Level

| Level | Visit rate per 30 days |
|---|---|
| Jarang Aktif | 0 ≤ x < 4 |
| Kurang Aktif | 4 ≤ x < 10 |
| Aktif | 10 ≤ x < 16 |
| Sangat Aktif | x ≥ 16 |

Kategori ini berasal dari kunjungan teramati, bukan profil internal generator. Jendela 30 hari dapat mencakup jeda antarmembership.

### 5.4 Activity Change

- Menurun: late < early.
- Meningkat: late > early.
- Stabil: late = early dan keduanya positif.
- Tidak Ada Kunjungan: late = early = 0.
- Unknown: jendela observasi tidak lengkap.

Persentase perubahan tidak terdefinisi jika early = 0. Nilai kosong pada recency dapat menunjukkan belum ada riwayat kunjungan; nilai kosong pada rata-rata durasi dapat menunjukkan tidak ada kunjungan dalam jendela terkait. Jangan mengisi semua nilai kosong dengan nol secara otomatis.

## 6. Churn Labeling

| Label | Status | Definition |
|---|---|---|
| 0 | Renewal | Periode berikutnya dimulai pada H+1 hingga H+7 dan telah teramati |
| 1 | Churn | Tidak ada perpanjangan dalam renewal window yang telah teramati lengkap |
| NULL | Unknown | Outcome belum dapat ditentukan |

Reaktivasi setelah H+7 tidak mengubah label churn periode sebelumnya. `churn_labeled.parquet` digunakan untuk EDA outcome lengkap; file ini bukan hasil train/test split.

## 7. Usage Guidelines

- Gunakan identifier sesuai unit analisis untuk menghindari penghitungan ganda.
- Untuk status member, gunakan `member_status`; status historis tidak boleh dianggap sebagai status terkini pada sistem produksi.
- Untuk pendapatan yang telah dibayar, filter `jenis_transaksi == "Pemasukan"` dan `status_pembayaran == "Lunas"` pada `transaction_analysis`.
- Untuk pendapatan produk, gunakan `subtotal` pada `product_analysis` dengan filter pembayaran yang sesuai; jangan menjumlahkan total transaksi berulang pada level detail.
- Untuk churn rate, gunakan `churn_labeled` dan hitung proporsi label 1 pada tingkat periode membership.
- Untuk model AE, gunakan hanya fitur yang tersedia hingga H-7. Jangan gunakan `churn_status`, `next_start_date`, `renewal_gap_days`, atau target `churn_label` sebagai fitur. Atribut berbasis tanggal referensi seperti `sisa_hari`, `status_periode`, dan `lama_bergabung_hari` harus dikeluarkan atau dihitung ulang secara point-in-time.
- Untuk FS, gunakan dataset sebagai referensi definisi indikator, bukan sebagai pengganti tabel operasional atau kontrak API.

## 8. How to Load the Datasets

Install dependencies jika diperlukan:

```bash
pip install pandas pyarrow
```

### 8.1 Load from GitHub (Recommended)

Gunakan Raw GitHub URL berikut untuk membaca dataset langsung dari Google Colab. URL menggunakan commit hash agar versi dataset konsisten. Repository harus dapat diakses; jika private, gunakan akses GitHub yang sah atau opsi lokal.

```python
import pandas as pd

BASE_PATH = "https://raw.githubusercontent.com/Asah-A26-CS109/summit-gym-dataset/38b06714cdf592854a593c61d91bde7276c36fec/dataset_prepared/"

membership_df = pd.read_parquet(BASE_PATH + "membership.parquet")
membership_analysis_df = pd.read_parquet(BASE_PATH + "membership_analysis.parquet")
member_status_df = pd.read_parquet(BASE_PATH + "member_status.parquet")
visit_analysis_df = pd.read_parquet(BASE_PATH + "visit_analysis.parquet")
transaction_analysis_df = pd.read_parquet(BASE_PATH + "transaction_analysis.parquet")
product_analysis_df = pd.read_parquet(BASE_PATH + "product_analysis.parquet")
churn_analysis_df = pd.read_parquet(BASE_PATH + "churn_analysis.parquet")
churn_labeled_df = pd.read_parquet(BASE_PATH + "churn_labeled.parquet")
```


### 8.2 Load from Local Directory

Jika repository `summit-gym-dataset` sudah di-clone atau diunduh, jalankan kode berikut dari root repository:

```python
from pathlib import Path
import pandas as pd

BASE_PATH = Path("dataset_prepared")

membership_df = pd.read_parquet(BASE_PATH / "membership.parquet")
membership_analysis_df = pd.read_parquet(BASE_PATH / "membership_analysis.parquet")
member_status_df = pd.read_parquet(BASE_PATH / "member_status.parquet")
visit_analysis_df = pd.read_parquet(BASE_PATH / "visit_analysis.parquet")
transaction_analysis_df = pd.read_parquet(BASE_PATH / "transaction_analysis.parquet")
product_analysis_df = pd.read_parquet(BASE_PATH / "product_analysis.parquet")
churn_analysis_df = pd.read_parquet(BASE_PATH / "churn_analysis.parquet")
churn_labeled_df = pd.read_parquet(BASE_PATH / "churn_labeled.parquet")
```


Sesuaikan `BASE_PATH` dengan working directory. Jika menggunakan repository `summit-gym-ds` dari root repository, gunakan `Path("EDA/dataset_prepared")`. Jika dijalankan dari folder dataset, gunakan `Path(".")`.

## 9. Reproducibility and Limitations

Dataset disiapkan melalui notebook `01_EDA_Preparation.ipynb` dan digunakan pada `02_EDA_SG.ipynb`. Gunakan versi clean V2 dan konfigurasi observasi yang sama untuk regenerasi.

Data sintetis tidak membuktikan perilaku pelanggan aktual, hubungan sebab-akibat, efektivitas reminder, atau peningkatan efisiensi operasional. Satu member dapat memiliki beberapa periode membership. Validasi model harus menggunakan pembagian data yang sesuai dan mencegah kebocoran informasi masa depan.

Dokumentasi dimensi dan nama kolom diperiksa melalui metadata Parquet; definisi transformasi mengikuti rancangan notebook EDA. Validasi isi baris, nilai kosong, keunikan identifier, dan konsistensi relasi perlu dilakukan dengan menjalankan notebook preparation.

---
**Project:** Summit Gym — Capstone Project  
**Program:** Asah 2026  
**Team:** A26-CS109  
**Division:** Data Science  
**Dataset Version:** V2
