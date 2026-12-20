# Summit Gym Analitik

Dasbor analitik berbasis **Streamlit** untuk memantau performa Summit Gym: membership, kunjungan, pendapatan, churn & renewal, serta perubahan aktivitas member menjelang membership berakhir. Metrik dan definisinya disusun mengikuti hasil _Exploratory Data Analysis_ (EDA) Summit Gym, dan dasbor ini disiapkan oleh tim Full-Stack (FS).

> **Demo:** https://summitgymdashboard.streamlit.app/
>
> Data yang digunakan adalah **data sintetis** yang dikembangkan berdasarkan struktur data dan kebutuhan bisnis Summit Gym. Angka pada dasbor tidak merepresentasikan kondisi operasional aktual.

---

## Daftar Isi

1. [Fitur](#fitur)
2. [Arsitektur dan Alur Data](#arsitektur-dan-alur-data)
3. [Struktur Folder](#struktur-folder)
4. [Menjalankan Secara Lokal](#menjalankan-secara-lokal)
5. [Konfigurasi](#konfigurasi)
6. [Kontrak API](#kontrak-api)
7. [Definisi Metrik](#definisi-metrik)
8. [Aturan Tanggal Acuan](#aturan-tanggal-acuan)
9. [Deploy ke Streamlit Community Cloud](#deploy-ke-streamlit-community-cloud)
10. [Catatan Data dan Validasi terhadap EDA](#catatan-data-dan-validasi-terhadap-eda)
11. [Pemecahan Masalah](#pemecahan-masalah)

---

## Fitur

Dasbor terdiri dari enam halaman yang dapat dipilih dari sidebar.

| Halaman                 | Isi utama                                                                                                                                                                                                                       |
| ----------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Overview**            | Ringkasan performa: total member, membership aktif, total pemasukan, total kunjungan. Daftar member yang perlu tindak lanjut (dengan saran tindakan), distribusi status keanggotaan, pilihan paket, dan tren pemasukan.         |
| **Membership**          | Total member, aktif, segera berakhir, dan kadaluwarsa. Pertumbuhan membership per bulan, pendaftaran baru vs perpanjangan vs reaktivasi, serta status dan pilihan paket.                                                        |
| **Kunjungan**           | Total kunjungan, pengunjung unik, rata-rata kunjungan per hari, dan rata-rata durasi. Perbandingan member dan non-member, tren kunjungan, frekuensi dan durasi, serta hari dan jam ramai.                                       |
| **Pendapatan**          | Pendapatan diterima, belum dibayar, rata-rata transaksi, dan status pembayaran. Tren bulanan, kontribusi paket membership (baru, perpanjangan, reaktivasi), pendapatan paket harian, penjualan produk, dan performa produk.     |
| **Churn & Renewal**     | Periode berlabel, renewal rate, churn rate, dan periode yang belum diketahui. Churn berdasarkan tingkat keaktifan, frekuensi dan recency kunjungan, lama bergabung, riwayat perpanjangan, dan paket.                            |
| **Perubahan Aktivitas** | Perubahan frekuensi kunjungan pada H-28 sampai H-7 sebelum membership berakhir dan hubungannya dengan churn. Prioritas intervensi dini (Critical, High, Medium, Low) dan daftar member untuk tindak lanjut yang dapat difilter. |

Semua angka memakai format Indonesia (titik sebagai pemisah ribuan, koma sebagai desimal).

---

## Arsitektur dan Alur Data

```
                  ┌────────────────────────┐
  Backend API ───▶│  services/api.py       │  cache 30 menit (st.cache_data)
  (atau mock/)    │  ambil() → JSON        │
                  └───────────┬────────────┘
                              ▼
                  ┌────────────────────────┐
                  │  services/data.py      │  tabel() → DataFrame
                  │  tanggal_acuan()       │  status_member()
                  │  services/metrik.py    │  muat(), KPI, label churn,
                  └───────────┬────────────┘  fitur churn
                              ▼
                  ┌────────────────────────┐
                  │  pages/*.py            │  KPI, grafik Plotly, tabel
                  │  components/ui.py      │  gaya dan komponen UI
                  └────────────────────────┘
```

Ringkasnya:

- **Sumber data** dipilih lewat secret `USE_MOCK`. Jika `true` (bawaan), data dibaca dari file JSON di folder `mock/`. Jika `false`, data diambil dari backend API.
- **Cache**: hasil pengambilan data disimpan 30 menit. Setelah mengubah kode atau data, lakukan _Reboot app_ atau _Clear cache_ (lihat [Pemecahan Masalah](#pemecahan-masalah)).
- **Tanggal acuan tunggal** dipakai oleh semua halaman supaya angka antarhalaman sinkron.

---

## Struktur Folder

```
summit_gym_dashboard/
├── app.py                      # Entry point: konfigurasi halaman dan navigasi
├── requirements.txt            # Dependensi Python
├── .gitignore
├── .streamlit/
│   └── config.toml             # Tema dan pengaturan klien
├── assets/
│   ├── logo.svg                # Logo sidebar
│   └── ikon.svg                # Ikon sidebar saat diciutkan
├── components/
│   └── ui.py                   # Gaya global, kartu KPI, format rupiah dan tanggal
├── mock/                       # Snapshot data untuk mode mock
│   ├── overview.json
│   ├── membership.json
│   └── kunjungan.json
├── pages/
│   ├── overview.py
│   ├── membership.py
│   ├── kunjungan.py
│   ├── pendapatan.py
│   ├── churn.py
│   └── perubahan_aktivitas.py
└── services/
    ├── api.py                  # Pengambilan data (API atau mock) + cache
    ├── data.py                 # Tabel, tanggal acuan, status member, statistik pengunjung
    └── metrik.py               # Definisi data dan metrik bersama (churn, fitur churn)
```

---

## Menjalankan Secara Lokal

**Prasyarat:** Python 3.11 atau lebih baru.

```bash
# 1. Masuk ke folder dasbor
cd summit_gym_dashboard

# 2. Buat dan aktifkan virtual environment
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate

# 3. Pasang dependensi
pip install -r requirements.txt

# 4. Jalankan
streamlit run app.py
```

Tanpa konfigurasi tambahan, dasbor berjalan dalam **mode mock** memakai data di folder `mock/`. Aplikasi terbuka di http://localhost:8501.

Untuk memakai data dari API saat pengembangan lokal, buat `.streamlit/secrets.toml` (file ini sudah masuk `.gitignore`, jangan di-commit):

```toml
USE_MOCK = false
API_URL = "https://alamat-backend-anda"
API_KEY = "kunci-rahasia"
TANGGAL_ACUAN = "2026-11-22"
```

---

## Konfigurasi

Semua konfigurasi dibaca dari `st.secrets` (lokal: `.streamlit/secrets.toml`; Streamlit Cloud: menu _Settings → Secrets_).

| Secret          | Wajib                   | Bawaan                                    | Keterangan                                                                                                         |
| --------------- | ----------------------- | ----------------------------------------- | ------------------------------------------------------------------------------------------------------------------ |
| `USE_MOCK`      | Tidak                   | `true`                                    | `true` membaca JSON di `mock/`, `false` mengambil data dari API.                                                   |
| `API_URL`       | Jika `USE_MOCK = false` | —                                         | URL dasar backend, tanpa garis miring di akhir.                                                                    |
| `API_KEY`       | Jika `USE_MOCK = false` | —                                         | Dikirim sebagai header `X-Dashboard-Key`.                                                                          |
| `TANGGAL_ACUAN` | Disarankan              | Tanggal kunjungan atau transaksi terakhir | Tanggal acuan global, format `YYYY-MM-DD`. Mengunci tampilan "data sampai tanggal X" dan memotong data setelahnya. |

Tema tampilan diatur di `.streamlit/config.toml`.

---

## Kontrak API

Permintaan dikirim sebagai:

```
GET {API_URL}/dashboard/{endpoint}
Header: X-Dashboard-Key: {API_KEY}
Timeout: 120 detik
```

Respons berupa objek JSON, boleh dibungkus dalam kunci `data`. Setiap kunci berisi larik baris yang diubah menjadi DataFrame.

| Halaman    | Endpoint                | Kunci dan kolom penting                                                                                                                                                                                                                                                                                                                                                                    |
| ---------- | ----------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Overview   | `/dashboard/overview`   | `membership` (`id_membership`), `riwayat_membership` (`id_membership`, `tanggal_mulai`, `tanggal_akhir`), `transaksi` (`id_transaksi`, `total_transaksi`, `status_pembayaran`, `tanggal_transaksi`, `jenis_transaksi`), `detail_transaksi` (`id_detail_transaksi`, `id_transaksi`, `id_produk`, `jumlah`, `subtotal`), `produk` (`id_produk`, `nama_produk`), `kunjungan` (`id_kunjungan`) |
| Membership | `/dashboard/membership` | `riwayat_membership` (`id_riwayat`, `id_membership`, `id_paket`, `tanggal_mulai`, `tanggal_akhir`, `jenis_periode`), `paket` (`id_paket`, `nama_paket`, `durasi`, `satuan_durasi`, `harga`), `membership` (`id_membership`, `id_pengunjung`), `pengunjung` (`id_pengunjung`, `nama_pengunjung`), `kunjungan` (`id_riwayat`, `tanggal_kunjungan`)                                           |
| Kunjungan  | `/dashboard/visits`     | `kunjungan` (`id_kunjungan`, `id_pengunjung`, `id_riwayat`, `tanggal_kunjungan`, `status_pengunjung`, `waktu_check_in`, `waktu_check_out`)                                                                                                                                                                                                                                                 |

Ketentuan format:

- Tanggal berformat ISO 8601 (`YYYY-MM-DD`).
- `jenis_periode` bernilai `baru`, `perpanjangan`, atau `reaktivasi`.
- `status_pengunjung` bernilai `Membership` atau `Non-Membership`.
- `status_pembayaran` dan `jenis_transaksi` dibandingkan tanpa membedakan huruf besar-kecil (`lunas`, `pemasukan`).

Jika pengambilan data gagal, dasbor menampilkan pesan _"Data belum bisa diambil"_ dan menghentikan halaman.

---

## Definisi Metrik

Definisi berikut dipusatkan di `services/metrik.py` dan `services/data.py`, dan mengikuti EDA.

**Status member** (dihitung dari `tanggal_akhir` terakhir setiap member terhadap tanggal acuan)

| Status          | Kondisi                             |
| --------------- | ----------------------------------- |
| Aktif           | Sisa masa berlaku lebih dari 7 hari |
| Segera berakhir | Sisa masa berlaku 0 sampai 7 hari   |
| Kadaluwarsa     | Sudah melewati `tanggal_akhir`      |

**Total member:** jumlah `id_membership` unik yang punya riwayat dengan `tanggal_mulai` sebelum atau pada tanggal acuan.

**Identitas pengunjung:** kunjungan member dipetakan lewat `id_riwayat` → `id_membership` → `id_pengunjung`. Kunjungan non-member memakai `id_pengunjung` langsung.

**Churn dan renewal:** sebuah periode membership dianggap **renewal** jika member memulai periode baru paling lambat 7 hari setelah `tanggal_akhir`, selain itu **churn**. Label hanya diberikan jika `tanggal_akhir` ≤ tanggal acuan − 7 hari. Sisanya berstatus _belum diketahui_.

**Tingkat keaktifan:** frekuensi kunjungan 30 hari sampai tanggal prediksi (H-7 sebelum membership berakhir), dinormalisasi dengan jumlah hari teramati.

| Tingkat      | Laju kunjungan per 30 hari |
| ------------ | -------------------------- |
| Jarang Aktif | kurang dari 4              |
| Kurang Aktif | 4 sampai kurang dari 10    |
| Aktif        | 10 sampai kurang dari 16   |
| Sangat Aktif | 16 atau lebih              |

**Perubahan aktivitas:** kunjungan dibandingkan pada dua jendela masing-masing 11 hari, yaitu **H-28 sampai H-18** (awal) dan **H-17 sampai H-7** (akhir).

| Status              | Kondisi                                                 |
| ------------------- | ------------------------------------------------------- |
| Tidak Ada Kunjungan | Tidak ada kunjungan di kedua jendela                    |
| Menurun             | Kunjungan jendela akhir lebih sedikit dari jendela awal |
| Meningkat           | Kunjungan jendela akhir lebih banyak dari jendela awal  |
| Stabil              | Jumlah kunjungan sama                                   |

**Prioritas intervensi dini** (hanya memakai informasi sampai H-7):

| Prioritas | Kondisi                                   | Saran                                                                     |
| --------- | ----------------------------------------- | ------------------------------------------------------------------------- |
| Critical  | Tidak ada kunjungan, atau Jarang Aktif    | Reminder personal dan pendekatan langsung untuk mengetahui kendala member |
| High      | Kurang Aktif, atau menurun lebih dari 50% | Reminder proaktif dan pemantauan aktivitas                                |
| Medium    | Menurun atau stabil                       | Reminder perpanjangan dan pemantauan berkala                              |
| Low       | Lainnya                                   | Reminder perpanjangan reguler sesuai kebutuhan operasional                |

**Pendapatan:** hanya transaksi berstatus _lunas_ dengan jenis _pemasukan_ yang dihitung sebagai pendapatan diterima. Transaksi belum dibayar ditampilkan terpisah.

---

## Aturan Tanggal Acuan

Aturan ini berlaku untuk semua halaman:

1. Satu tanggal acuan global. Jika `TANGGAL_ACUAN` tidak diisi, dipakai tanggal terakhir pada data (tanpa jam).
2. Data setelah tanggal acuan dibuang, termasuk data uji atau data masa depan.
3. Kolom tanggal dari sumber data berisi tanggal tanpa jam. Jika suatu hari API mulai mengirim jam, filter per hari sebaiknya memakai `kolom < acuan + pd.Timedelta(days=1)` agar data pada tanggal acuan tidak terbuang.

Teks "Data sampai/per _tanggal_" di setiap halaman menampilkan tanggal acuan yang sedang berlaku.

---

## Deploy ke Streamlit Community Cloud

1. Push repositori ke GitHub.
2. Di https://share.streamlit.io, pilih _New app_ dan arahkan ke repositori serta branch.
3. Isi _Main file path_ dengan `summit_gym_dashboard/app.py` (sesuaikan jika folder dasbor berada di tempat lain).
4. Buka _Advanced settings → Secrets_ dan isi konfigurasi:

   ```toml
   USE_MOCK = false
   API_URL = "https://alamat-backend-anda"
   API_KEY = "kunci-rahasia"
   TANGGAL_ACUAN = "2026-11-22"
   ```

5. Deploy. Setiap _push_ ke branch yang sama memicu pembaruan otomatis.

Jangan menaruh `API_KEY` di dalam repositori. File `.streamlit/secrets.toml` sudah diabaikan oleh `.gitignore`.

---

## Catatan Data dan Validasi terhadap EDA

Folder `mock/` adalah snapshot data yang sama dengan yang dipakai pada EDA, sehingga dapat dipakai untuk memvalidasi perhitungan dasbor. Pada **mode mock** dengan tanggal acuan **22 November 2026**, angka dasbor sama dengan EDA:

| Metrik                                | Nilai                       |
| ------------------------------------- | --------------------------- |
| Total member                          | 1.000                       |
| Aktif / Segera berakhir / Kadaluwarsa | 132 / 43 / 825              |
| Total periode membership              | 3.109                       |
| Total kunjungan                       | 37.413                      |
| Pengunjung unik                       | 1.309                       |
| Member / non-member pernah berkunjung | 968 / 964                   |
| Periode berlabel churn                | 2.902 (207 belum diketahui) |
| Renewal rate / churn rate             | 65,4% / 34,6%               |
| Pendapatan diterima                   | Rp 738.355.500              |
| Transaksi lunas                       | 7.976                       |

Pada **mode API**, angka dapat berbeda dari snapshot EDA karena data di backend terus berubah selama pengembangan dan pengujian. Contoh yang sudah ditelusuri: total member tampil **999** (bukan 1.000) dan membership aktif **131** (bukan 132), karena riwayat member dengan ID 994 di database berbeda dari snapshot EDA (periodenya kini bertanggal setelah 22 November 2026 sehingga berada di luar tanggal acuan). Selisih ini berasal dari perubahan data sumber, bukan dari kesalahan perhitungan dasbor.

Hal lain yang perlu diingat:

- Analisis churn dan perubahan aktivitas bersifat **retrospektif** pada data yang sama dan data sintetis, serta satu member dapat memiliki beberapa periode membership.
- API dapat memuat data uji bertanggal setelah tanggal acuan. Data tersebut otomatis dikecualikan oleh aturan tanggal acuan.

---

## Pemecahan Masalah

| Masalah                                 | Penyebab dan solusi                                                                                                                                     |
| --------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Perubahan kode atau data tidak terlihat | Data di-_cache_ 30 menit. Pastikan perubahan sudah di-_push_, lalu pilih _Manage app → ⋮ → Reboot app_, atau tekan **C → Clear cache** di aplikasi.     |
| Pesan "Data belum bisa diambil"         | Backend tidak merespons atau `API_URL` / `API_KEY` salah. Cek secrets dan status backend, lalu muat ulang halaman. Timeout permintaan adalah 120 detik. |
| Angka berbeda antara dasbor dan EDA     | Pastikan `USE_MOCK` dan `TANGGAL_ACUAN` sesuai, lalu lihat bagian [Catatan Data dan Validasi terhadap EDA](#catatan-data-dan-validasi-terhadap-eda).    |
| Angka antarhalaman tidak sinkron        | Isi `TANGGAL_ACUAN` di secrets agar semua halaman memakai tanggal yang sama.                                                                            |
| Aplikasi lambat saat pertama dibuka     | Data awal cukup besar (puluhan ribu baris). Muat pertama memerlukan beberapa detik, sesudahnya memakai cache.                                           |
| Gagal memasang dependensi               | Pastikan memakai Python 3.11 atau lebih baru, dan periksa apakah versi paket di `requirements.txt` tersedia di PyPI.                                    |
