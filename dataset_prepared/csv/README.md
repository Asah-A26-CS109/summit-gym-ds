# SUMMIT GYM --- Data Preparation & Churn Analysis

Dokumentasi ini menjelaskan dataset hasil penyiapan (*prepared
datasets*) untuk proyek **Summit Gym**. Dataset disusun untuk mendukung
analisis membership, kunjungan, transaksi, produk, serta penyusunan
target churn/renewal yang dapat digunakan pada tahap analisis dan
pengembangan model selanjutnya.

## 1. Tujuan Proyek

Proyek ini berfokus pada penyiapan data operasional gym agar dapat
digunakan secara konsisten untuk kebutuhan analisis, dashboard, dan
proses prediksi risiko churn.

Cakupan dataset yang tersedia meliputi:

-   Data membership dan riwayat periode membership.
-   Status member berdasarkan periode membership.
-   Aktivitas kunjungan member dan non-member.
-   Transaksi dan penjualan produk.
-   Informasi perilaku membership untuk analisis churn.
-   Dataset berlabel churn/renewal untuk kebutuhan supervised learning.

> README ini mendokumentasikan file CSV yang disediakan. Tahapan feature
> engineering lanjutan, pemodelan, training, evaluasi model, dan
> deployment tidak termasuk dalam cakupan dokumentasi dataset ini.

## 2. Daftar Dataset

Seluruh file menggunakan format CSV.

  -----------------------------------------------------------------------------------------------------
  File                                          Jumlah baris         Jumlah kolom Keterangan
  ------------------------------------- -------------------- -------------------- ---------------------
  `membership_prepared.csv`                            1.000                    6 Data dasar
                                                                                  membership, identitas
                                                                                  member, tanggal
                                                                                  pendaftaran, dan lama
                                                                                  bergabung.

  `membership_analysis_prepared.csv`                   3.109                   21 Riwayat periode
                                                                                  membership beserta
                                                                                  informasi paket dan
                                                                                  status periode.

  `member_status_prepared.csv`                         1.000                   21 Data status
                                                                                  membership yang
                                                                                  disiapkan untuk
                                                                                  melihat status member
                                                                                  pada periode terkait.

  `visit_analysis_prepared.csv`                       37.413                   21 Data kunjungan, waktu
                                                                                  check-in/check-out,
                                                                                  durasi kunjungan, dan
                                                                                  kategori waktu.

  `transaction_analysis_prepared.csv`                  8.416                   15 Data transaksi, nilai
                                                                                  transaksi, metode dan
                                                                                  status pembayaran,
                                                                                  serta kategori
                                                                                  transaksi.

  `product_analysis_prepared.csv`                      9.426                   13 Detail transaksi
                                                                                  produk, jumlah item,
                                                                                  harga, subtotal, dan
                                                                                  kategori produk.

  `churn_analysis_prepared.csv`                        3.109                   41 Dataset analisis
                                                                                  churn yang
                                                                                  menggabungkan
                                                                                  informasi membership
                                                                                  dan indikator
                                                                                  aktivitas kunjungan,
                                                                                  termasuk hasil label.

  `churn_labeled_prepared.csv`                         2.902                   41 Dataset dengan
                                                                                  outcome churn/renewal
                                                                                  yang sudah diketahui;
                                                                                  digunakan sebagai
                                                                                  data berlabel.
  -----------------------------------------------------------------------------------------------------

File-file tersebut juga tersedia dalam arsip `dataset_prepared_csv.zip`.

## 3. Penjelasan Dataset Churn

Unit analisis churn adalah **satu periode membership**. Dengan demikian,
satu `id_membership` dapat muncul pada beberapa baris apabila member
memiliki lebih dari satu periode membership.

Kolom target pada dataset:

    Nilai `churn_label` Makna
  --------------------- -------------------------
                    `0` Renewal
                    `1` Churn
                 `NULL` Outcome belum diketahui

Pada `churn_analysis_prepared.csv`, distribusi label yang tercatat
adalah:

  Status                          Jumlah   Persentase
  -------------------------- ----------- ------------
  Renewal (`0`)                    1.898       61,05%
  Churn (`1`)                      1.004       32,29%
  Belum diketahui (`NULL`)           207        6,66%
  **Total**                    **3.109**     **100%**

`churn_labeled_prepared.csv` berisi 2.902 baris dengan label yang sudah
diketahui, yaitu 1.898 Renewal dan 1.004 Churn. Sebanyak 207 baris
dengan outcome yang belum diketahui tidak termasuk dalam file berlabel
tersebut.

### Catatan penting penggunaan label

-   `churn_label` merupakan target untuk klasifikasi biner.
-   Baris dengan nilai `NULL` bukan kelas ketiga dan tidak dimasukkan
    sebagai data berlabel.
-   `id_membership` dan `id_riwayat` berfungsi sebagai
    identitas/penelusuran data; jangan otomatis memperlakukannya sebagai
    fitur model.
-   `next_start_date` merupakan informasi periode berikutnya yang
    digunakan dalam proses pembentukan label. Kolom ini mengandung
    informasi masa depan sehingga tidak boleh digunakan sebagai fitur
    prediksi.
-   Titik prediksi yang ditetapkan pada proses labeling adalah H-7.
    Fitur model harus merepresentasikan informasi yang tersedia paling
    lambat pada titik tersebut untuk menghindari *data leakage*.
-   Data sintetis menggambarkan pola sesuai parameter pembentukan data
    dan tidak serta-merta merepresentasikan perilaku aktual seluruh
    member gym.

## 4. Gambaran Kolom per Dataset

### Membership

`membership_prepared.csv` memuat identitas membership (`id_membership`),
identitas pengunjung (`id_pengunjung`), nomor kartu, tanggal daftar,
bulan daftar, dan lama bergabung.

`membership_analysis_prepared.csv` menambahkan informasi riwayat
periode, seperti `id_riwayat`, `id_paket`, `tanggal_mulai`,
`tanggal_akhir`, `jenis_periode`, durasi membership, status periode,
serta informasi paket dan harga.

`member_status_prepared.csv` memiliki struktur informasi periode
membership yang serupa, dengan kolom `status_member` untuk menunjukkan
status member.

### Kunjungan

`visit_analysis_prepared.csv` berisi catatan aktivitas kunjungan, antara
lain:

-   Identitas kunjungan dan pengunjung.
-   Tanggal kunjungan.
-   Status pengunjung.
-   Waktu check-in dan check-out.
-   Durasi kunjungan dalam menit.
-   Bulan, hari, dan jam kunjungan.
-   Kategori waktu kunjungan.
-   Informasi membership dan paket yang terkait, apabila tersedia.

### Transaksi dan Produk

`transaction_analysis_prepared.csv` berisi informasi transaksi seperti
kode transaksi, kategori, total transaksi, metode pembayaran, status
pembayaran, tanggal transaksi, dan jenis transaksi.

`product_analysis_prepared.csv` berisi rincian item produk dalam
transaksi, termasuk nama produk, kategori produk, jumlah item, harga
satuan, subtotal, dan informasi transaksi terkait.

### Churn

`churn_analysis_prepared.csv` menggabungkan informasi periode
membership, profil dasar member, paket, label churn, dan indikator
aktivitas kunjungan. Beberapa indikator aktivitas yang tersedia antara
lain frekuensi kunjungan 30 hari, jarak hari sejak kunjungan terakhir,
rata-rata durasi kunjungan, tingkat aktivitas, serta perubahan
aktivitas.

## 5. Relasi Data

Kolom ID dapat digunakan sebagai acuan untuk memahami hubungan
antardataset. Relasi utama yang tampak dari struktur file adalah:

-   `id_membership`: menghubungkan data membership dengan beberapa
    periode riwayat membership.
-   `id_pengunjung`: menghubungkan identitas member/pengunjung dengan
    data kunjungan.
-   `id_riwayat`: menghubungkan periode membership dengan data transaksi
    atau kunjungan yang memiliki referensi periode.
-   `id_paket`: menghubungkan informasi paket pada membership,
    kunjungan, dan transaksi.
-   `id_transaksi`: menghubungkan data transaksi dengan rincian produk
    pada `product_analysis_prepared.csv`.

Tidak semua baris harus memiliki nilai relasi. Sebagai contoh, transaksi
kunjungan harian atau pengunjung non-membership dapat tidak memiliki
referensi `id_riwayat` atau `id_membership`.

## 6. Struktur File yang Disarankan

Simpan file dengan susunan berikut agar mudah digunakan oleh anggota tim
dan proses analisis:

``` text
summit-gym-ds/
├── README.md
└── dataset_prepared_csv/
    ├── churn_analysis_prepared.csv
    ├── churn_labeled_prepared.csv
    ├── member_status_prepared.csv
    ├── membership_analysis_prepared.csv
    ├── membership_prepared.csv
    ├── product_analysis_prepared.csv
    ├── transaction_analysis_prepared.csv
    └── visit_analysis_prepared.csv
```

Struktur di atas merupakan susunan dokumentasi yang disarankan, bukan
klaim bahwa seluruh folder tersebut sudah tersedia pada setiap salinan
repository.

## 7. Membaca Dataset

Dataset dapat dibaca menggunakan Python dan pandas.

``` python
import pandas as pd

membership = pd.read_csv(
    "dataset_prepared_csv/membership_prepared.csv"
)

visit = pd.read_csv(
    "dataset_prepared_csv/visit_analysis_prepared.csv"
)

churn = pd.read_csv(
    "dataset_prepared_csv/churn_analysis_prepared.csv"
)

churn_labeled = pd.read_csv(
    "dataset_prepared_csv/churn_labeled_prepared.csv"
)
```

Untuk memeriksa struktur dan kondisi awal dataset:

``` python
print(churn.shape)
print(churn.info())
print(churn.isna().sum())
print(churn["churn_label"].value_counts(dropna=False))
```

Jika file CSV menggunakan pemisah selain koma, sesuaikan parameter `sep`
pada `pd.read_csv()` dengan format file yang digunakan.

## 8. Validasi dan Penggunaan Data

Sebelum dataset digunakan untuk analisis lanjutan atau integrasi,
lakukan pemeriksaan berikut:

1.  **Struktur dan tipe data** --- pastikan nama kolom, jumlah kolom,
    dan tipe data sesuai kebutuhan.
2.  **Missing value dan duplikasi** --- periksa nilai kosong serta baris
    duplikat, kemudian tangani berdasarkan aturan dataset.
3.  **Hasil data wrangling** --- pastikan hasil transformasi dan
    penggabungan data sesuai dengan sumbernya.
4.  **Hasil labeling** --- periksa jumlah kelas Renewal, Churn, dan
    outcome yang belum diketahui.
5.  **Konsistensi relasi** --- periksa kecocokan ID antartabel dan
    kemungkinan data yang tidak memiliki pasangan relasi.
6.  **Kesiapan dataset** --- pastikan file yang diserahkan memiliki
    struktur dan isi yang sesuai dengan kebutuhan pengguna berikutnya.

Untuk integrasi ke dashboard atau layanan backend, gunakan nama kolom
dan tipe data secara konsisten. Konfigurasi koneksi, skema tabel, serta
proses sinkronisasi ke Supabase/API perlu mengikuti implementasi pada
repository dan kesepakatan tim terkait; dokumentasi ini tidak menetapkan
konfigurasi koneksi tersebut.

## 9. Batasan Interpretasi

-   Dataset yang didokumentasikan merupakan hasil penyiapan data untuk
    proyek Summit Gym.
-   Nilai kosong dapat memiliki makna berbeda bergantung pada kolom dan
    konteks relasinya; jangan mengubah seluruh nilai kosong menjadi nol
    tanpa pemeriksaan.
-   Status transaksi seperti `Lunas` dan `Belum_Bayar` perlu
    dipertimbangkan ketika menghitung pendapatan atau penjualan
    terealisasi.
-   Data kunjungan non-membership tidak selalu memiliki relasi ke
    riwayat membership.
-   Hasil analisis dan model yang menggunakan dataset ini perlu
    mempertimbangkan periode observasi, titik prediksi, dan potensi
    kebocoran informasi.

## 10. Catatan

README ini disusun berdasarkan struktur dan isi file CSV yang tersedia.
Perubahan nama kolom, proses preprocessing, aturan labeling, atau
pembaruan dataset perlu diikuti dengan pembaruan dokumentasi agar
informasi yang digunakan tim tetap konsisten.
