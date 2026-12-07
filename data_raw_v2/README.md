# Summit Gym — Dokumentasi Regenerasi Dataset Sintetis V2

Dokumen ini mencatat proses regenerasi empat dataset V2 (Riwayat Membership, Kunjungan, Transaksi, Detail Transaksi), hasil aktualnya dibandingkan dengan _Parameter Final V2_ (`Parameter_Final_Summit_Gym_V2_1.txt`, isinya identik dengan `Parameter_Final_Summit_Gym_V2.txt`), penyesuaian yang dilakukan selama proses, perbaikan data setelah regenerasi, serta hasil audit independen dan panduan memakai data.

- Model utama: Supervised Learning (prediksi churn, prediksi di H−7). Model pembanding: Anomaly Detection.
- Periode observasi: 1 Januari 2025 – 22 November 2026. Seed: 42.
- Pembaruan terakhir: 7 Desember 2026 (format tanggal seluruh CSV diseragamkan ke ISO, bagian 4.7).

> Dataset sintetis tidak membuktikan pola perilaku member gym yang sebenarnya.

**Dokumen terkait**

| Dokumen                                                           | Isi                                                                   |
| ----------------------------------------------------------------- | --------------------------------------------------------------------- |
| `Dictionary.docx`                                                 | Kamus data final dan ERD sembilan tabel                               |
| `audit_report.md` (hasil `audit_data.py`, 7 Des 2026 pukul 10:08) | Audit independen struktur, relasi antar tabel, dan konsistensi bisnis |
| `Parameter_Final_Summit_Gym_V2_1.txt`                             | Parameter simulasi yang menjadi acuan bagian 3                        |
| `simulation_metadata.csv`                                         | Metadata simulasi per periode (penurunan, anomali, dan lain-lain)     |
| `konversi_tanggal_iso.py`                                         | Konversi format tanggal CSV final ke ISO (bagian 4.7)                 |

---

## 1. Ringkasan status

| Tahap                                                                                                                           | Status                                                                                                |
| ------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------- |
| Regenerasi Riwayat Membership V2                                                                                                | Selesai                                                                                               |
| Regenerasi Kunjungan V2 (termasuk perbaikan parsing tanggal dan pola anomali)                                                   | Selesai                                                                                               |
| Regenerasi Transaksi V2 dan Detail Transaksi V2                                                                                 | Selesai                                                                                               |
| Audit keselarasan internal empat tabel                                                                                          | Lulus 41/41 pemeriksaan                                                                               |
| Verifikasi penurunan aktivitas menjelang jatuh tempo terhadap metadata                                                          | Selesai (bagian 5)                                                                                    |
| Audit independen lintas tabel dan lima master data (`audit_data.py`)                                                            | Selesai: 181 lolos, 0 error, 1 warning, 14 info (bagian 7.2).                                         |
| Perbaikan data setelah regenerasi (jam kunjungan, pengunjung, format file)                                                      | Selesai (bagian 4.5)                                                                                  |
| Kamus data final dan ERD                                                                                                        | Selesai (`Dictionary.docx`); ada ketidakselarasan kecil dengan data (bagian 8)                        |
| `validasi_kualitas_kunjungan.py` pada data final (periode aktif, observasi, pola anomali)                                       | Selesai: 37.413 baris; pemeriksaan yang dapat diuji lulus (bagian 7)                                  |
| `validasi_bentrok_kunjungan.py` pada data final                                                                                 | Selesai: 0 waktu invalid, 0 bentrok loker, 0 bentrok pengunjung (bagian 7)                            |
| `validasi_kualitas_riwayat.py`, `validasi_keselarasan_regenerasi.py`, `cek_decline_metadata.py` dijalankan ulang pada CSV 7 Des | Selesai: 0 error 0 warning; 41/41 lulus; angka churn dan penurunan identik dengan README (bagian 7.1) |
| README (dokumen ini)                                                                                                            | Diperbarui 7 Des 2026                                                                                 |
| Pelabelan (fitur dan target) serta pembagian train/test                                                                         | **Belum dimulai**                                                                                     |
| Validasi final seluruh dataset, lalu tahap simulasi                                                                             | Menunggu penyelesaian pelabelan dan validasi final seluruh dataset sebelum simulasi                   |

---

## 2. Hasil regenerasi

Angka pada bagian 2.1 sampai 2.4 sudah dicocokkan ulang dengan CSV final (6 Des 2026), kecuali yang bersumber dari metadata (profil keaktifan, penurunan, dan anomali).

### 2.1 Riwayat Membership

| Item                                           | Hasil                                                                                                                                          |
| ---------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------- |
| Total periode                                  | 3.109                                                                                                                                          |
| Membership unik                                | 1.000 (setiap membership punya tepat satu periode `baru`)                                                                                      |
| Jenis periode                                  | baru 1.000; perpanjangan 1.898; reaktivasi 211                                                                                                 |
| Paket                                          | ID 2 (Gym 1 Bulan): 1.516; ID 4 (Gym + Treadmill 1 Bulan): 1.593                                                                               |
| Profil keaktifan (jumlah periode)              | aktif 1.079; sangat aktif 991; kurang aktif 674; jarang aktif 365                                                                              |
| Periode dengan penurunan menjelang jatuh tempo | 911 (29,3%)                                                                                                                                    |
| Periode dengan anomali tambahan                | 296 (9,5%)                                                                                                                                     |
| Jenis anomali                                  | perubahan jam 57; penurunan frekuensi 55; peningkatan frekuensi 54; jeda kunjungan panjang 46; kunjungan tidak teratur 43; perubahan durasi 41 |
| `renewal_probability` internal                 | min 0,05; rata-rata 0,6594; maks 0,95                                                                                                          |
| Tanggal mulai                                  | 2025-01-01 sampai 2026-11-22                                                                                                                   |

Validasi `validasi_kualitas_riwayat.py` (dijalankan ulang pada CSV 7 Des): 0 error, 0 warning. Cakupan: struktur kolom, missing value, PK, FK, jumlah data (1.000 membership, masing-masing tepat satu periode `baru`), jenis periode dan paket (hanya ID 2 dan 4), tanggal (durasi tepat satu bulan kalender, tanggal periode pertama sama dengan tanggal daftar), kronologi tanpa overlap dengan jeda perpanjangan dan reaktivasi sesuai parameter, serta metadata simulasi (profil keaktifan valid, peluang renewal 5%–95%, kolom penurunan dan anomali konsisten).

### 2.2 Kunjungan

| Item            | Hasil  |
| --------------- | ------ |
| Total kunjungan | 37.413 |
| Membership      | 35.913 |
| Non-Membership  | 1.500  |

### 2.3 Transaksi dan Detail Transaksi

| Item                     | Hasil                                                    |
| ------------------------ | -------------------------------------------------------- |
| Total transaksi          | 8.416                                                    |
| Membership               | 3.109 (satu per periode, termasuk reaktivasi)            |
| Kunjungan Harian         | 1.500 (satu per kunjungan Non-Membership)                |
| Penjualan Produk         | 3.741 (10% dari seluruh kunjungan)                       |
| Pengeluaran              | 66 (Listrik dan Air 23; Gaji Karyawan 23; insidental 20) |
| Status pembayaran produk | Lunas 3.367; Belum_Bayar 374 (rasio 90:10)               |
| Metode pembayaran        | QRIS 2.870; Transfer 2.802; Cash 2.744                   |
| Detail Transaksi         | 9.426 baris untuk 3.741 transaksi produk                 |

`transaksi.py` versi terbaru langsung membentuk `transaksi_clean` dan `detail_transaksi_clean`. Generator `detail_transaksi.py` terpisah dan file `rencana_detail_transaksi_raw.csv` (alur lama) tidak lagi diperlukan.

### 2.4 Proporsi churn aktual

Definisi: renewal = periode berikutnya (ID membership sama) dimulai H+1 sampai H+7; churn = tidak ada periode lanjutan sampai H+7, atau periode lanjutan baru dimulai H+8 sampai H+60 (reaktivasi tidak mengubah label churn periode sebelumnya); belum diketahui (NULL) = jatuh tempo setelah 15 November 2026 tanpa periode lanjutan.

| Item                              | Hasil                                                   |
| --------------------------------- | ------------------------------------------------------- |
| Periode dengan outcome diketahui  | 2.902                                                   |
| Churn / renewal / belum diketahui | 1.004 / 1.898 / 207                                     |
| **Churn keseluruhan**             | **34,6%** (1.004/2.902)                                 |
| Churn periode pertama             | 47,6% (444/932)                                         |
| Churn periode berikutnya          | 28,4% (560/1.970); perpanjangan 26,1%; reaktivasi 50,3% |
| Reaktivasi                        | 211 periode = 21,0% dari periode churn                  |

Churn berdasarkan kategori keaktifan:

| Kategori     | Periode | Outcome diketahui | Churn | Renewal | NULL | Churn aktual | Churn dasar (parameter) |
| ------------ | ------- | ----------------- | ----- | ------- | ---- | ------------ | ----------------------- |
| sangat aktif | 991     | 915               | 104   | 811     | 76   | 11,4%        | 15%                     |
| aktif        | 1.079   | 1.018             | 285   | 733     | 61   | 28,0%        | 30%                     |
| kurang aktif | 674     | 625               | 340   | 285     | 49   | 54,4%        | 55%                     |
| jarang aktif | 365     | 344               | 275   | 69      | 21   | 79,9%        | 80%                     |

Churn aktual berada sedikit di bawah peluang dasar karena bonus renewal sebelumnya (+3 pp per renewal, maks +15 pp) dan bonus paket Gym + Treadmill (+5 pp), dikurangi efek penurunan aktivitas.

### 2.5 Struktur dan format file final

Inventaris jumlah baris dan kolom diambil dari audit independen (bagian 7.2). Format tanggal mengikuti CSV versi 7 Desember 2026, setelah penyeragaman ke ISO (bagian 4.7).

| File                           | Delimiter |  Baris | Kolom | Format tanggal / waktu                         |
| ------------------------------ | --------- | -----: | ----: | ---------------------------------------------- |
| `pengunjung_clean.csv`         | `;`       |  1.500 |     5 | Tidak ada                                      |
| `membership_clean.csv`         | `,`       |  1.000 |     4 | `tanggal_daftar`: yyyy-mm-dd                   |
| `paket_clean.csv`              | `,`       |      4 |     5 | Tidak ada                                      |
| `riwayat_membership_clean.csv` | `;`       |  3.109 |     6 | `tanggal_mulai`, `tanggal_akhir`: yyyy-mm-dd   |
| `kategori_transaksi_clean.csv` | `,`       |      8 |     3 | Tidak ada                                      |
| `produk_clean.csv`             | `,`       |     31 |     5 | Tidak ada                                      |
| `kunjungan_clean.csv`          | `;`       | 37.413 |     9 | `tanggal_kunjungan`: yyyy-mm-dd; jam: HH:MM:SS |
| `transaksi_clean.csv`          | `;`       |  8.416 |    10 | `tanggal_transaksi`: yyyy-mm-dd HH:MM:SS       |
| `detail_transaksi_clean.csv`   | `;`       |  9.426 |     6 | Tidak ada                                      |

**Catatan format:**

- Format tanggal **seragam** di seluruh file: `yyyy-mm-dd` untuk kolom DATE dan `yyyy-mm-dd HH:MM:SS` untuk `tanggal_transaksi` (DATETIME). Delimiter masih **tidak seragam** (`,` atau `;`, lihat tabel), sehingga setiap file tetap dibaca dengan delimiter masing-masing (contoh kode di bagian 10).
- Detik pada `tanggal_transaksi` selalu `:00`. Pada versi 6 Desember detik sudah dihilangkan (bagian 4.5), sehingga `:00` hanya melengkapi format DATETIME dan tidak mengembalikan presisi detik yang hilang.
- `riwayat_membership_clean.csv` dan `kunjungan_clean.csv` diawali BOM UTF-8. Gunakan `encoding="utf-8-sig"` agar nama kolom pertama tidak terbaca dengan karakter tambahan.
- Kolom ID yang boleh kosong (`id_pengunjung`, `id_riwayat`, dan `id_paket` pada Kunjungan; `id_riwayat` dan `id_kunjungan` pada Transaksi) tertulis sebagai desimal di CSV (contoh `285.0`) karena terdapat nilai kosong. `total_transaksi` juga tertulis dalam format desimal (contoh `25000.0`).
- `id_detail_transaksi` telah ditambahkan pada `detail_transaksi_clean.csv` sebagai **primary key**.
- `no_telp` tersimpan tanpa angka 0 di depan (contoh `81819600133`, 11 digit) dan dipertahankan sebagai teks. Lihat bagian 4.5 dan 6.

---

## 3. Perbandingan dengan Parameter Final V2

Keterangan status: **Sesuai** = hasil sesuai parameter; **Berbeda** = hasil berbeda dari rencana; **Asumsi** = keputusan tambahan yang tidak diatur parameter; **Belum diverifikasi** = belum diukur.

| Parameter                                    | Rencana                                                                                                     | Hasil aktual                                                                                                                                                                                                                     | Status                          |
| -------------------------------------------- | ----------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------- |
| Seed                                         | 42                                                                                                          | 42 (kunjungan dan transaksi)                                                                                                                                                                                                     | Sesuai                          |
| Periode data                                 | 1 Jan 2025 – 22 Nov 2026                                                                                    | Mulai paling awal 2025-01-01; paling akhir 2026-11-22                                                                                                                                                                            | Sesuai                          |
| Member                                       | 1.000                                                                                                       | 1.000 membership unik                                                                                                                                                                                                            | Sesuai                          |
| Kunjungan non-member                         | 1.500                                                                                                       | 1.500                                                                                                                                                                                                                            | Sesuai                          |
| Jumlah periode                               | ±3.800 (estimasi, bukan target)                                                                             | 3.109                                                                                                                                                                                                                            | Berbeda                         |
| Churn seluruh periode                        | ±26% (estimasi)                                                                                             | 34,6%                                                                                                                                                                                                                            | Berbeda                         |
| Churn periode pertama                        | ±43% (estimasi)                                                                                             | 47,6%                                                                                                                                                                                                                            | Berbeda                         |
| Churn dasar per profil                       | 15 / 30 / 55 / 80%                                                                                          | 11,4 / 28,0 / 54,4 / 79,9%                                                                                                                                                                                                       | Sesuai (lihat 2.4)              |
| Waktu renewal                                | H+1–2: 70%; H+3–7: 30%                                                                                      | 70,2% / 29,8%                                                                                                                                                                                                                    | Sesuai                          |
| Reaktivasi                                   | 20% dari churn                                                                                              | 21,0%                                                                                                                                                                                                                            | Sesuai                          |
| Waktu reaktivasi                             | H+8–15: 50%; H+16–30: 35%; H+31–60: 15%                                                                     | 50,2% / 35,5% / 14,2%                                                                                                                                                                                                            | Sesuai                          |
| Batas peluang renewal                        | Min 5%, maks 95% (usulan belum disepakati eksplisit)                                                        | Diterapkan: min 0,05, maks 0,95, rata-rata 0,6594 (realisasi renewal 65,4%)                                                                                                                                                      | Asumsi                          |
| Periode membership                           | Satu bulan kalender, akhir inklusif, tanpa overlap, jeda minimum satu hari                                  | Lulus `validasi_kualitas_riwayat.py` dan audit independen (E01 sampai E03)                                                                                                                                                       | Sesuai                          |
| Atribut `jenis_periode`                      | Baru, perpanjangan, dan reaktivasi (disepakati bersama FS)                                                  | Digunakan untuk membedakan jenis periode dan sudah tercantum di kamus data final                                                                                                                                                 | Sesuai                          |
| Probabilitas penurunan menjelang jatuh tempo | 30% per periode                                                                                             | 29,3% (911/3.109)                                                                                                                                                                                                                | Sesuai                          |
| Awal penurunan                               | H−21 sampai H−14                                                                                            | 100% pada H−14 sampai H−21; median H−17                                                                                                                                                                                          | Sesuai                          |
| Besar penurunan                              | 40–80%                                                                                                      | 0,40–0,80; rata-rata 0,60; berupa persentase, bukan jumlah tetap                                                                                                                                                                 | Sesuai                          |
| Pengurangan peluang renewal akibat penurunan | 10–25 pp                                                                                                    | Peluang churn 46,9% dengan penurunan vs. 29,6% tanpa penurunan (selisih 17,3 pp; pengukuran tidak langsung)                                                                                                                      | Sesuai                          |
| Anomali tambahan                             | 10% per periode                                                                                             | 9,5% (296/3.109)                                                                                                                                                                                                                 | Sesuai                          |
| Distribusi enam jenis anomali                | Merata (usulan belum disepakati)                                                                            | Acak: 41 sampai 57 per jenis                                                                                                                                                                                                     | Asumsi                          |
| Kunjungan: durasi, loker, jam operasional    | 45–150 menit; 30 loker; Sen–Sab 05–21, Minggu 06–17                                                         | Lulus `validasi_kualitas_kunjungan.py` (bagian periode aktif, jam, durasi, loker). Dicek ulang pada CSV final: durasi 45–150 menit, 30 loker, check-in dan check-out dalam jam buka (Sen–Sab 05:00–21:00; Minggu 06:00–17:00)    | Sesuai                          |
| Preferensi waktu                             | 25 / 15 / 30 / 20 / 10%; 80% mengikuti kebiasaan                                                            | Parameter diatur di generator. Distribusi aktual kunjungan paling banyak berada pada pukul 13:00–16:59, yaitu 10.774 kunjungan (28,8%). Angka ini menggambarkan waktu kunjungan aktual, bukan preferensi yang dinyatakan member. | Asumsi                          |
| Distribusi keaktifan awal per member         | 15 / 35 / 30 / 20%                                                                                          | Parameter ditetapkan dalam generator, tetapi distribusi aktual tidak dapat diverifikasi karena atribut profil keaktifan tidak tersedia dalam dataset final. \| Belum diverifikasi \|                                             | Belum diverifikasi              |
| Paket tetap / berganti                       | 90% / 10%                                                                                                   | Terdapat 202 pergantian paket dari 2.109 transisi antarperiode (9,6%). Secara keseluruhan, 148 dari 1.000 member (14,8%) pernah berganti paket setidaknya satu kali.                                                             | Sesuai sebagian (lihat catatan) |
| Transaksi                                    | Satu per periode; satu per kunjungan non-member; produk 10% dari kunjungan; produk 90% lunas; 20 insidental | Sesuai angka pada 2.3; relasi dan nominal terkonfirmasi audit independen (D01 sampai D06)                                                                                                                                        | Sesuai                          |
| Detail transaksi                             | 1–4 jenis produk; 1–3 item; subtotal dan total konsisten                                                    | Lulus audit empat tabel dan audit independen (D01, D03)                                                                                                                                                                          | Sesuai                          |

**Catatan interpretasi:**

1. **Jumlah periode dan churn:** jumlah periode aktual serta angka churn berbeda dari estimasi awal generator. Angka tersebut merupakan hasil aktual simulasi, bukan kesalahan validasi data.
2. **Jenis periode:** penggunaan atribut `jenis_periode` telah mengikuti keputusan yang disepakati bersama FS dan sudah didokumentasikan dalam kamus data.
3. **Preferensi waktu:** distribusi pukul 13:00–16:59 merupakan distribusi kunjungan yang tercatat pada dataset. Data tersebut tidak dapat digunakan untuk menyimpulkan preferensi pribadi member.
4. **Pergantian paket:** angka 9,6% dihitung berdasarkan jumlah transisi antarperiode, sedangkan 14,8% dihitung berdasarkan jumlah member yang pernah berganti paket. Keduanya menggunakan denominator berbeda sehingga tidak dapat dibandingkan secara langsung. Angka transisi 9,6% mendekati parameter 10%, tetapi proporsi member yang pernah berganti paket mencapai 14,8%.
5. **5. Distribusi keaktifan awal:** parameter distribusi keaktifan awal sebesar 15 / 35 / 30 / 20% ditetapkan dalam generator. Namun, distribusi aktual per member tidak dapat dihitung karena atribut profil keaktifan tidak tersedia pada dataset final. Oleh karena itu, kesesuaian antara parameter dan hasil aktual belum dapat diverifikasi.

---

## 4. Penyesuaian yang Dilakukan

### 4.1 Perbaikan Pembacaan Tanggal (Sumber 13.540 Pelanggaran Semu)

**Gejala.** `validasi_kualitas_kunjungan.py` melaporkan 6.619 kunjungan Membership sebelum `tanggal_mulai` dan 6.921 kunjungan sesudah `tanggal_akhir` (dari total 36.450 kunjungan), padahal pemeriksaan manual menunjukkan bahwa data tersebut valid.

**Penyebab.** Pada versi 5 Desember, file CSV menggunakan format tanggal yang berbeda. `riwayat_membership_clean.csv` menggunakan format `dd/mm/yyyy`, sedangkan `kunjungan_clean.csv`, `membership_clean.csv`, dan `simulation_metadata.csv` menggunakan format `yyyy-mm-dd`. Pembacaan menggunakan `pd.to_datetime(format='mixed', dayfirst=True)` menyebabkan hari dan bulan pada tanggal ISO tertukar apabila nilai harinya ≤ 12. Sebagai contoh, `2025-02-01` terbaca sebagai 2 Januari.

Mengganti pengaturan `dayfirst` tidak menyelesaikan masalah karena pengaturan yang benar untuk satu file justru dapat menghasilkan pembacaan yang salah pada file lain. Dengan demikian, sumber masalah berada pada proses parsing tanggal, bukan pada isi CSV.

**Dampak pada generator.** `kunjungan.py` menggunakan pola parsing yang sama untuk `tanggal_daftar`, `anomaly_start_date`, dan `decline_start_date`. Akibatnya, tanggal-tanggal tersebut terbaca tertukar:

- 368 dari 1.000 tanggal daftar berbeda dari tanggal sebenarnya.
- 118 dari 296 tanggal awal anomali berbeda dari tanggal sebenarnya.
- 324 dari 911 tanggal awal penurunan berbeda dari tanggal sebenarnya.

Seluruh tanggal yang terdampak memiliki nilai hari ≤ 12. Kesalahan tersebut menyebabkan:

- 63 kunjungan Non-Membership tercatat pada atau setelah tanggal daftar, padahal generator dirancang menempatkannya sebelum tanggal daftar.
- 7 dari 26 anomali jeda kunjungan panjang tidak muncul karena anomali dipasang pada tanggal yang salah.
- Tren penurunan menjelang jatuh tempo kurang terlihat. Sebelum perbaikan, 625 dari 878 riwayat menunjukkan arah penurunan yang sesuai.

**Perbaikan.** Parser tanggal ketat diterapkan pada `validasi_kualitas_kunjungan.py` dan `kunjungan.py`. Parser mengenali format ISO dan `dd/mm/yyyy` menggunakan regex, tanpa `dayfirst` maupun `format='mixed'`. Format campuran atau format yang tidak dikenali akan menghasilkan error eksplisit agar tidak terjadi interpretasi tanggal secara keliru.

| Pemeriksaan                                       |       Sebelum | Setelah perbaikan parsing (regenerasi ke-2) |
| ------------------------------------------------- | ------------: | ------------------------------------------: |
| Kunjungan Membership sebelum / sesudah masa aktif | 6.619 / 6.921 |                                       0 / 0 |
| Non-Membership pada atau setelah tanggal daftar   |            63 |                                           0 |
| Jeda kunjungan panjang sesuai pola                |         19/26 |                                       26/26 |
| Penurunan menjelang jatuh tempo, arah sesuai      | 625/878 (71%) |                               724/878 (82%) |
| Penurunan frekuensi, arah sesuai                  |         25/31 |                                       26/31 |
| Peningkatan frekuensi, arah sesuai                |         12/28 |                                       16/28 |
| Kunjungan tidak teratur sesuai pola               |         10/35 |                                       13/33 |

### 4.2 Pola Anomali "Kunjungan Tidak Teratur"

Setelah parsing tanggal diperbaiki, anomali `kunjungan_tidak_teratur` masih gagal pada 15 dari 28 riwayat yang memiliki jendela pengamatan cukup. Penyebabnya adalah desain generator sebelumnya: sisa target frekuensi diisi dengan tanggal acak sehingga kunjungan menjadi terlalu rapat dan jeda panjang yang seharusnya terbentuk justru hilang.

Untuk mengatasi masalah tersebut, fungsi `build_irregular_dates` ditulis ulang dengan penyesuaian berikut:

- Kunjungan dibentuk dalam kelompok (klaster) yang dipisahkan oleh jeda 6–11 hari kosong.
- Frekuensi target dipertahankan dengan memperbesar ukuran klaster, bukan dengan mengisi tanggal secara acak.
- Jumlah klaster dibatasi hingga maksimum target frekuensi dikurangi satu agar tetap terdapat klaster dengan selang kunjungan pendek.
- Jika jendela pengamatan terlalu sempit untuk memuat satu jeda, jumlah kunjungan setelah awal anomali dikurangi seperlunya.

Hasil pengujian terhadap 40.000 skenario simulasi acak menunjukkan:

- 0 duplikat tanggal.
- 0 tanggal di luar blok pengamatan.
- Pola jeda dan selang pendek terbentuk pada 100% skenario yang layak.

Penyesuaian ini memiliki konsekuensi terhadap frekuensi kunjungan. Dalam simulasi, rata-rata jumlah kunjungan setelah awal anomali berkurang sekitar 1,5 pada profil sangat aktif, 0,4 pada profil aktif, serta mendekati 0 pada profil kurang aktif dan jarang aktif. Pada profil jarang aktif, pola anomali hampir tidak dapat diamati karena jumlah kunjungan terlalu sedikit.

Definisi "tidak teratur" tidak ditetapkan secara numerik dalam parameter awal. Oleh karena itu, penggunaan klaster dan jeda 6–11 hari merupakan keputusan implementasi generator.

### 4.3 Penyesuaian Validator `validasi_kualitas_kunjungan.py`

Validator `validasi_kualitas_kunjungan.py` disesuaikan agar pemeriksaan lebih sesuai dengan karakteristik data dan aturan yang ditetapkan.

Penyesuaian yang dilakukan meliputi:

- Menggunakan parser tanggal ketat sebagaimana dijelaskan pada bagian 4.1.
- Mengubah pemeriksaan kunjungan Non-Membership terhadap tanggal daftar menjadi informasi, bukan assertion, karena hubungan tersebut tidak diatur secara eksplisit dalam parameter.
- Menguji anomali `kunjungan_tidak_teratur` hanya jika jendela pengamatan setelah `anomaly_start_date` minimal 10 hari.
- Menguji anomali `perubahan_durasi` hanya jika terdapat minimal dua kunjungan setelah `anomaly_start_date`.
- Memperjelas pesan informasi untuk anomali frekuensi yang diuji melalui bagian tren.

Sementara itu, assertion untuk periode aktif Membership, rentang observasi, jam operasional, durasi kunjungan, dan penggunaan loker tetap dipertahankan.

### 4.4 Skrip Bantu Diagnosis (Read-only)

Beberapa skrip bantu digunakan untuk menelusuri penyebab ketidaksesuaian dan memeriksa hasil implementasi tanpa mengubah data.

| Skrip                          | Fungsi                                                                                                                                        |
| ------------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------- |
| `diagnosa_tanggal.py`          | Menampilkan string tanggal mentah dan menguji interpretasi format tanggal.                                                                    |
| `diagnosa_anomali.py`          | Menampilkan rincian pemeriksaan jeda, pola tidak teratur, dan peningkatan frekuensi.                                                          |
| `verifikasi_hipotesis_swap.py` | Memeriksa dan membuktikan adanya tanggal tertukar pada proses pembacaan generator.                                                            |
| `diagnosa_tidak_teratur.py`    | Memisahkan penyebab kegagalan pembentukan pola kunjungan tidak teratur.                                                                       |
| `cek_decline_metadata.py`      | Menampilkan statistik penurunan, hubungan dengan churn, dan churn berdasarkan kategori keaktifan dari metadata yang digunakan dalam simulasi. |

**Catatan:** Hasil analisis berbasis metadata generator tidak otomatis menjadi atribut yang tersedia pada CSV final. Khusus distribusi keaktifan awal per member sebesar 15 / 35 / 30 / 20%, kesesuaiannya dengan hasil aktual belum dapat diverifikasi karena atribut profil keaktifan tidak tersedia dalam dataset final.

### 4.5 Perbaikan Data Setelah Regenerasi (6 Desember 2026)

Setelah regenerasi dan audit independen, beberapa temuan diperbaiki langsung pada CSV final. Perbandingan versi 5 Desember dengan versi 6 Desember menunjukkan perubahan berikut.

Tabel `riwayat_membership`, `membership`, `paket`, `produk`, dan `kategori_transaksi` tidak mengalami perubahan isi maupun struktur. Sementara itu, tabel `detail_transaksi` mengalami penambahan kolom primary key.

| Tabel              | Perubahan                                                                                                                                                                                                                                                                                                                                      | Alasan dan Dampak                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| ------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `kunjungan`        | `id_kunjungan` 960 (pengunjung 686, 1 Maret 2025): jam 07:29–09:04 menjadi 08:50–10:25. `id_kunjungan` 28496 (pengunjung 730, 12 Juli 2026): jam 08:14–10:10 menjadi 09:28–11:24.                                                                                                                                                              | Dua pengunjung tercatat dua kali pada hari yang sama dengan jam kunjungan yang tumpang tindih (temuan audit F05b). Jam mulai digeser tepat setelah check-out kunjungan sebelumnya (959 selesai 08:49; 28494 selesai 09:27), sementara durasi dipertahankan (95 dan 116 menit). Setelah perbaikan, tidak ditemukan tumpang tindih waktu pengunjung maupun penggunaan loker.                                                                             |
| `transaksi`        | `id_transaksi` 503 (kunjungan 960): waktu `2025-03-01 07:36:37` menjadi `01/03/2025 08:55` (pada CSV 7 Des tertulis `2025-03-01 08:55:00`, bagian 4.7).                                                                                                                                                                                        | Waktu transaksi dipindahkan agar tetap berada dalam rentang jam kunjungan yang baru. Akibatnya, ID 503 kini memiliki waktu lebih akhir daripada ID 504 (07:39), sehingga menjadi temuan WARN D07b (bagian 7.2). Transaksi 6639 (kunjungan 28496, 09:59) tetap berada dalam jam kunjungan yang baru.                                                                                                                                                    |
| `pengunjung`       | `id_pengunjung` 1439: nama "Aldi Permata" menjadi "Hanum Permata". `id_pengunjung` 1195: alamat "Ngesrep, Semarang" menjadi "Jl. Tirto Agung No. 89, Sumurboto".                                                                                                                                                                               | Ditemukan dua pasang nama dan alamat yang sama dengan ID berbeda (temuan audit G04, kandidat duplikat orang). Setelah perubahan, kedua pasangan tidak lagi muncul sebagai temuan.                                                                                                                                                                                                                                                                      |
| `detail_transaksi` | Penambahan kolom `id_detail_transaksi` sebagai primary key pada `detail_transaksi_clean.csv`.                                                                                                                                                                                                                                                  | Penambahan ID unik untuk mengidentifikasi setiap baris detail transaksi. Kolom ini melengkapi identitas setiap record dan menjadi primary key pada tabel detail transaksi.                                                                                                                                                                                                                                                                             |
| Format file        | `kunjungan.tanggal_kunjungan`: `yyyy-mm-dd` menjadi `dd/mm/yyyy`. `transaksi.tanggal_transaksi`: `yyyy-mm-dd HH:MM:SS` menjadi `dd/mm/yyyy HH:MM` (detik dihilangkan). Delimiter `pengunjung` berubah dari `,` menjadi `;`. Pada `pengunjung.no_telp`, angka 0 di depan hilang pada 1.500 baris (contoh `081819600133` menjadi `81819600133`). | Perubahan format tanggal dan delimiter menyesuaikan format CSV final. Presisi detik pada waktu transaksi dan angka 0 di depan nomor telepon tidak dipertahankan. Nomor telepon tetap disimpan sebagai teks dengan panjang 11 digit sesuai keputusan yang digunakan pada dataset final. Konsekuensinya, format tanggal dan delimiter antarfile menjadi beragam (bagian 2.5), sehingga pembacaan setiap file harus menggunakan pengaturan masing-masing. |

> Catatan: perubahan format tanggal pada baris "Format file" di atas bersifat historis. Format tanggal berikutnya diubah lagi pada 7 Desember 2026 (bagian 4.7).

### 4.6 Keputusan Data Setelah Audit

Beberapa temuan audit menghasilkan keputusan interpretasi data yang disepakati tim, bukan perubahan terhadap struktur atau isi dataset.

- **Dua kunjungan atau lebih dalam sehari oleh pengunjung Non-Membership yang sama.** Tim mengonfirmasi bahwa kondisi ini diperbolehkan selama jam check-in dan check-out tidak tumpang tindih. Kondisi tersebut diperiksa secara manual pada empat baris terkait, yaitu 959/960 dan 28494/28496. Oleh karena itu, audit memperlakukan temuan ini sebagai INFO, bukan warning.
- **Urutan `id_transaksi` 503 dan 504 (temuan WARN D07b).** Setelah jam kunjungan 960 digeser (butir 4.5), waktu transaksi 503 ikut dipindah menjadi 2025-03-01 08:55:00, sehingga lebih akhir daripada transaksi 504 (07:39:00). Ini kekeliruan kecil yang tidak disengaja: 1 pasangan dari 8.416 transaksi (0,01%). Tim memutuskan membiarkannya dan tidak memperbaikinya. Nilai transaksi tidak berubah, dan pemeriksaan tanggal dan jam transaksi terhadap kunjungan (F06a dan F06b) tetap lolos. ID dan `kode_transaksi` tidak ditukar agar `kode_transaksi` tetap sinkron dengan `id_transaksi` (D07a) dan tidak ada perubahan data tambahan. Warning ini sengaja dibiarkan tampil pada audit. Urutkan transaksi dengan `tanggal_transaksi`, bukan `id_transaksi`.
- **Kolom `stok` pada tabel `produk`.** Kolom tersebut merepresentasikan stok berjalan dengan satu nilai untuk setiap produk, bukan stok awal. Dataset juga tidak memiliki tabel mutasi stok. Total penjualan kumulatif melebihi nilai stok pada seluruh 31 produk. Oleh karena itu, kolom `stok` tidak digunakan untuk analisis ketersediaan produk.

### 4.7 Penyeragaman Format Tanggal ke ISO (7 Desember 2026)

Backend meminta seluruh tanggal berformat `yyyy-mm-dd`. Perubahan dilakukan pada CSV final dengan skrip terpisah `konversi_tanggal_iso.py`, tanpa menyentuh logika generator.

| File                           | Kolom                            | Sebelum          | Sesudah             |
| ------------------------------ | -------------------------------- | ---------------- | ------------------- |
| `riwayat_membership_clean.csv` | `tanggal_mulai`, `tanggal_akhir` | dd/mm/yyyy       | yyyy-mm-dd          |
| `kunjungan_clean.csv`          | `tanggal_kunjungan`              | dd/mm/yyyy       | yyyy-mm-dd          |
| `transaksi_clean.csv`          | `tanggal_transaksi`              | dd/mm/yyyy HH:MM | yyyy-mm-dd HH:MM:SS |
| `membership_clean.csv`         | `tanggal_daftar`                 | yyyy-mm-dd       | tidak berubah       |

- Kolom bertipe DATE memakai `yyyy-mm-dd`. Hanya `tanggal_transaksi` (DATETIME) yang menyertakan waktu, sesuai kamus data.
- **Cara menjalankan:** `python konversi_tanggal_iso.py <folder_csv_6_des> <folder_hasil>`. Skrip hanya memproses tiga file pada tabel di atas, tidak menimpa file sumber, dan aman dijalankan ulang (kolom yang sudah ISO dilewati).
- **Cara kerja:** tiap nilai dicocokkan dengan regex ketat (tanpa `dayfirst` maupun `format='mixed'`) dan dicek keberadaannya di kalender. Format campuran dalam satu kolom, nilai kosong, atau tanggal yang tidak ada (misalnya 31/02/2025) menghasilkan error eksplisit.
- **Verifikasi bawaan:** setelah menulis, skrip membaca ulang kedua versi lalu memastikan kolom dan jumlah baris sama, kolom non-tanggal identik, dan seluruh tanggal setara (37.413 kunjungan, 3.109 riwayat, 8.416 transaksi). BOM, delimiter, dan akhir baris (CRLF) dipertahankan.
- **Skrip generator:** `kunjungan.py`, `riwayat_membership.py`, dan `transaksi.py` sudah menulis format ISO sejak versi 5 Desember, sehingga tidak ada perubahan pada logika penulisannya. Format dd/mm/yyyy pada CSV 6 Desember tidak berasal dari generator (butir 4.5). Satu-satunya perubahan kode adalah pada `transaksi.py`, yang membaca `riwayat_membership_clean.csv` dengan `%d/%m/%Y`; kini `%Y-%m-%d` (3 baris: satu komentar dan dua format parsing). `kunjungan.py` tidak perlu diubah karena parser ketatnya mengenali ISO maupun dd/mm/yyyy.
- **Jangan menjalankan ulang generator untuk mengganti format.** Generator menulis ulang CSV dan menghilangkan perbaikan pasca-regenerasi (butir 4.5 dan langkah 6 di bagian 9). Gunakan `konversi_tanggal_iso.py` pada CSV final.
- **Validasi ulang pada CSV 7 Desember:** `validasi_kualitas_kunjungan.py` dan `audit_data.py` (7 Des 2026 pukul 10:08) sudah dijalankan ulang. Hasil `validasi_kualitas_kunjungan.py` sama dengan CSV 6 Desember (0 pelanggaran periode membership, 0 kunjungan Non-Membership pada atau setelah tanggal daftar). Hasil audit: 181 check lolos, 0 ERROR, 1 WARN (D07b), dan 14 INFO; selisih satu INFO dari audit 6 Desember hanya karena G09b tidak lagi muncul (bagian 7.2). Validator membaca seluruh kolom tanggal sebagai `%Y-%m-%d`.
- **Validasi ulang skrip lainnya (7 Des 2026):** `validasi_kualitas_riwayat.py`, `validasi_keselarasan_regenerasi.py`, `validasi_bentrok_kunjungan.py`, dan `cek_decline_metadata.py` sudah dijalankan ulang pada CSV berformat ISO. Hasilnya: riwayat 0 error dan 0 warning (3.109 riwayat, 1.000 membership); keselarasan empat tabel lulus 41/41 pemeriksaan; bentrok kunjungan 0 waktu invalid, 0 bentrok loker, 0 bentrok pengunjung (37.413 kunjungan); `cek_decline_metadata.py` membaca `tanggal_mulai`, `tanggal_akhir`, dan `decline_start_date` sebagai `%Y-%m-%d` dan menghasilkan angka identik dengan bagian 2.4 dan 5. Tidak ada angka di README yang berubah akibat validasi ulang ini.

---

## 5. Verifikasi penurunan aktivitas menjelang jatuh tempo

| Item                                   | Aktual                                                                         | Parameter                            |
| -------------------------------------- | ------------------------------------------------------------------------------ | ------------------------------------ |
| Periode dengan penurunan               | 911 dari 3.109 (29,3%)                                                         | 30%                                  |
| Awal penurunan                         | H−14 sampai H−21 pada 100% periode; median H−17; semuanya sebelum H−10 dan H−7 | H−21 sampai H−14                     |
| `decline_rate`                         | 0,40–0,80; rata-rata 0,60 (persen, bukan jumlah tetap)                         | 40–80%                               |
| Penurunan di kelompok churn            | 39,2% (394/1.004)                                                              | Tidak ditetapkan per kelompok        |
| Penurunan di kelompok renewal          | 23,5% (446/1.898)                                                              | Tidak ditetapkan per kelompok        |
| Peluang churn dengan / tanpa penurunan | 46,9% (n=840) / 29,6% (n=2.062)                                                | Pengurangan peluang renewal 10–25 pp |

Penurunan ditetapkan acak 30% per periode sebelum keputusan renewal, lalu menurunkan peluang renewal (parameter bagian 9, revisi final). Karena itu penurunan lebih sering di kelompok churn, tetapi sekitar seperempat kelompok renewal juga mengalaminya. Aturan lama (75% kelompok churn dan 10–15% kelompok renewal) tidak lagi berlaku. Bukti tidak langsung dari data kunjungan konsisten: laju kunjungan pada H−7 sampai H turun ±24% pada kelompok churn dan ±11% pada renewal dibanding H−31 sampai H−22, dan penurunan tuntas sekitar H−14.

---

## 6. Perbedaan dari rencana dan asumsi tambahan

| #   | Topik                                           | Rencana                                          | Dipakai                                                                                                                                                                                                                                     | Status                                                                                        |
| --- | ----------------------------------------------- | ------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| 1   | Format tanggal antar-file                       | Tidak dibahas                                    | Versi 7 Des: semua kolom DATE memakai `yyyy-mm-dd`; `tanggal_transaksi` memakai `yyyy-mm-dd HH:MM:SS`. (Versi 6 Des: `riwayat`, `kunjungan`, `transaksi` memakai `dd/mm/yyyy`; versi 5 Des: `kunjungan` dan `transaksi` ISO.)               | Diseragamkan atas permintaan backend (bagian 4.7).                                            |
| 2   | Estimasi jumlah periode dan churn               | ±3.800 periode; churn ±26%; periode pertama ±43% | 3.109 periode; churn 34,6%; periode pertama 47,6%.                                                                                                                                                                                          | Berbeda; bukan target wajib. Peluang dasar tidak diturunkan untuk mengejar proporsi tertentu. |
| 3   | Batas peluang renewal                           | Usulan 5%–95% belum disepakati                   | Diterapkan.                                                                                                                                                                                                                                 | Asumsi.                                                                                       |
| 4   | Distribusi enam jenis anomali                   | Usulan merata                                    | Acak (41–57 per jenis).                                                                                                                                                                                                                     | Asumsi.                                                                                       |
| 5   | Kunjungan tidak teratur                         | Definisi angka tidak ditentukan                  | Klaster dengan jeda 6–11 hari kosong; target dipertahankan (butir 4.2).                                                                                                                                                                     | Asumsi; perlu persetujuan.                                                                    |
| 6   | Jeda kunjungan panjang                          | Angka tidak ditentukan                           | Jeda 12–18 hari sejak `anomaly_start_date`.                                                                                                                                                                                                 | Asumsi.                                                                                       |
| 7   | Perubahan durasi                                | Angka tidak ditentukan                           | Durasi dipilih dari 45–65 atau 120–150 menit (dipotong jam tutup).                                                                                                                                                                          | Asumsi.                                                                                       |
| 8   | Kunjungan Non-Membership                        | Tidak ada aturan terhadap tanggal daftar         | Dipilih dari seluruh 1.500 pengunjung; jika pengunjung itu kelak punya membership, kunjungannya ditempatkan sebelum tanggal daftar.                                                                                                         | Asumsi.                                                                                       |
| 9   | Preferensi jam                                  | "Setiap member memiliki kebiasaan sendiri"       | Preferensi dipilih ulang per periode membership, bukan satu per member.                                                                                                                                                                     | Perlu konfirmasi (memengaruhi `visit_consistency`).                                           |
| 10  | Atribut `jenis_periode`                         | Perlu konfirmasi FS                              | Dipakai; ada di kamus data final.                                                                                                                                                                                                           | Perlu konfirmasi FS.                                                                          |
| 11  | Detail transaksi                                | Generator terpisah                               | Dibentuk langsung oleh `transaksi.py`.                                                                                                                                                                                                      | Perubahan alur.                                                                               |
| 12  | Kolom `stok`                                    | Tidak dibahas                                    | Stok berjalan, bukan stok awal; tanpa tabel mutasi (butir 4.6).                                                                                                                                                                             | Keputusan; dicatat di kamus.                                                                  |
| 13  | Kunjungan non-member lebih dari sekali per hari | Tidak ada aturan                                 | Boleh, asalkan jam tidak tumpang tindih (butir 4.6).                                                                                                                                                                                        | Disetujui tim.                                                                                |
| 14  | `id_detail_transaksi`                           | Kamus final: PK Auto Increment                   | Kolom `id_detail_transaksi` telah ditambahkan ke `detail_transaksi_clean.csv` sebagai primary key. Kunci alami `(id_transaksi, id_produk)` tetap dapat digunakan sebagai kombinasi identifikasi jika keunikannya terjaga (lolos audit B01). | Keputusan: kolom primary key ditambahkan ke CSV final.                                        |
| 15  | Format `no_telp`                                | Kamus: VARCHAR (20)                              | CSV versi 6 Des tanpa angka 0 di depan (`8xxxxxxxxxx`, 11 digit). Nilai dipertahankan sebagai teks tanpa pemulihan angka 0 di depan.                                                                                                        | Keputusan: format dipertahankan sesuai CSV final.                                             |

---

## 7. Status Validasi dan Audit

### 7.1 Validator pada Pipeline

| Validator                            | Cakupan                                                                                                                     | Hasil                                                                                                                           |
| ------------------------------------ | --------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------- |
| `validasi_kualitas_riwayat.py`       | Struktur, missing value, PK, FK, jumlah data, jenis periode dan paket, tanggal, tanggal daftar, kronologi, metadata riwayat | 0 error, 0 warning (dijalankan ulang pada CSV 7 Des)                                                                            |
| `validasi_keselarasan_regenerasi.py` | Keselarasan internal Riwayat, Kunjungan, Transaksi, Detail                                                                  | 41/41 lulus (kunjungan: 37.413 baris; dijalankan ulang pada CSV 7 Des)                                                          |
| `validasi_kualitas_kunjungan.py`     | Struktur, PK/FK, pemisahan Membership/Non-Membership, periode aktif, tanggal observasi, jam operasional, durasi, dan loker  | Lulus pada 37.413 baris; 0 pelanggaran periode membership (dijalankan ulang pada CSV 7 Des: hasil sama)                         |
| `validasi_kualitas_kunjungan.py`     | Pemeriksaan pola anomali kunjungan berdasarkan metadata                                                                     | Pemeriksaan pola yang dapat diuji selesai; hasil tren perlu ditafsirkan sebagai indikator, bukan bukti pasti perubahan perilaku |
| `validasi_bentrok_kunjungan.py`      | Bentrok penggunaan loker, bentrok waktu pengunjung, dan waktu kunjungan invalid                                             | 0 data waktu invalid, 0 bentrok loker, 0 bentrok pengunjung (dijalankan ulang pada CSV 7 Des)                                   |
| `cek_decline_metadata.py`            | Penurunan, churn, kategori keaktifan                                                                                        | Selesai; dijalankan ulang pada CSV 7 Des, angka identik dengan bagian 2.4 dan 5                                                 |
| `audit_data.py`                      | Audit independen sembilan tabel (bagian 7.2)                                                                                | 181 check lolos, 0 error, 1 warning, 14 info (audit 7 Des 2026 pukul 10:08 pada CSV berformat ISO)                              |

**Ringkasan validasi ulang pada CSV 7 Desember** (`validasi_kualitas_riwayat.py`, `validasi_keselarasan_regenerasi.py`, `cek_decline_metadata.py`):

| Validator                            | Hasil utama                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| ------------------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `validasi_kualitas_riwayat.py`       | 3.109 riwayat, 1.000 membership, 4 paket, 3.109 baris metadata; 0 error, 0 warning. Jenis periode: perpanjangan 1.898, baru 1.000, reaktivasi 211. Paket: ID 2 = 1.516, ID 4 = 1.593. Profil keaktifan: aktif 1.079, sangat aktif 991, kurang aktif 674, jarang aktif 365.                                                                                                                                                                                                                                |
| `validasi_keselarasan_regenerasi.py` | 41/41 lulus: PK, FK, tanggal, jam, status kunjungan, komposisi transaksi (Membership 3.109; harian 1.500; produk 3.741; pengeluaran 66), detail transaksi (9.426 baris; subtotal = jumlah x harga satuan; 1–3 item per jenis produk; 1–4 jenis produk per transaksi), metode dan status pembayaran, serta pengeluaran rutin (23 + 23) dan insidental (20). Validasi harga terhadap master Produk/Paket dan nama kategori tidak dicakup skrip ini; hal itu dicakup `audit_data.py` (D02, D04, D05a, D06a). |
| `cek_decline_metadata.py`            | Churn 1.004, renewal 1.898, NULL 207; churn keseluruhan 34,6%. Penurunan 911 periode (29,3%); churn dengan penurunan 46,9% (n=840) vs tanpa penurunan 29,6% (n=2.062); awal penurunan H−14 sampai H−21 (median H−17); besaran 0,40–0,80 (rata-rata 0,60). Churn per kategori sama dengan tabel pada bagian 2.4.                                                                                                                                                                                           |

**Ringkasan validasi kualitas kunjungan** (hasil yang sama diperoleh pada CSV versi 6 dan 7 Desember; pada versi 7 Desember seluruh kolom tanggal kunjungan, riwayat, membership, dan metadata terbaca sebagai `%Y-%m-%d`):

Validator memeriksa total 37.413 data kunjungan, terdiri dari 35.913 kunjungan Membership dan 1.500 kunjungan Non-Membership.

Hasil pemeriksaan menunjukkan:

- Tidak ditemukan kunjungan sebelum tanggal mulai atau setelah tanggal akhir membership (0 pelanggaran).
- Tidak ditemukan pelanggaran tanggal daftar pada kunjungan Non-Membership (0 kasus).
- Pemeriksaan struktur, PK/FK, periode aktif, tanggal observasi, jam operasional, durasi, dan loker lolos.
- Seluruh 3.109 riwayat membership berada dalam jendela observasi dan dapat direkonsiliasi dengan metadata.

Pemeriksaan pola anomali:

- `pre_expiry_decline`: 729 dari 878 riwayat dengan observasi cukup menunjukkan arah yang sesuai.
- `penurunan_frekuensi`: 24 dari 31 riwayat menunjukkan arah yang sesuai.
- `peningkatan_frekuensi`: 18 dari 28 riwayat menunjukkan arah yang sesuai. Hasil ini belum cukup untuk memastikan bahwa peningkatan frekuensi benar-benar terjadi.
- `jeda_kunjungan_panjang`: 26/26 pemeriksaan pola teramati.
- `kunjungan_tidak_teratur`: 25/25 pemeriksaan pola teramati; 10 riwayat tidak diuji karena jendela observasi setelah `anomaly_start_date` kurang dari 10 hari.
- `perubahan_durasi`: 33/33 pemeriksaan pola teramati.
- `perubahan_jam`: 47/47 pemeriksaan pola teramati. Hasil ini menunjukkan bahwa pola dapat diperiksa, bukan membuktikan bahwa jam kunjungan benar-benar berubah.

Catatan: hasil tren menunjukkan tingkat kesesuaian pola pada riwayat yang memiliki observasi cukup, bukan tingkat kelulusan seluruh riwayat. Pemeriksaan tersebut juga belum membuktikan bahwa setiap perubahan perilaku yang tercatat dalam metadata benar-benar terjadi.

**Ringkasan validasi bentrok waktu:**

Validasi tambahan dilakukan menggunakan `validasi_bentrok_kunjungan.py` terhadap 37.413 data kunjungan.

| Pemeriksaan              |  Hasil |
| ------------------------ | -----: |
| Total data kunjungan     | 37.413 |
| Data waktu valid         | 37.413 |
| Data waktu invalid       |      0 |
| Bentrok penggunaan loker |      0 |
| Bentrok waktu pengunjung |      0 |

Tidak ditemukan penggunaan loker oleh lebih dari satu pengunjung pada rentang waktu yang bertumpang tindih. Tidak ditemukan pula kunjungan ganda oleh pengunjung yang sama dengan waktu yang bertumpang tindih.

Metadata terhadap versi final Riwayat: jumlah `id_riwayat` sama (3.109), `decline_start_date` selalu jatuh pada H−14 sampai H−21 terhadap `tanggal_akhir` riwayat, dan seluruh 296 `anomaly_start_date` berada di dalam periode riwayatnya. Metadata lama tidak otomatis dianggap final; konfirmasi ulang jika riwayat diregenerasi lagi.

### 7.2 Audit Independen `audit_data.py` (7 Des 2026, pukul 10:08)

`audit_data.py` memeriksa sembilan tabel utama secara bersamaan dan sengaja tidak memakai kode generator, sehingga hasilnya menjadi pembuktian terpisah. Script secara otomatis memilih sembilan file CSV utama yang telah dibersihkan (`*_clean.csv`) dan mengabaikan CSV lain seperti file raw, file pendukung, serta metadata.

Tanggal dibaca dengan parser ketat per kolom, sehingga tidak terpengaruh masalah `dayfirst` pada butir 4.1.

Ringkasan: **181 check lolos, 0 ERROR, 1 WARN, 14 INFO.** Audit dijalankan pada CSV 7 Desember (format tanggal ISO, bagian 4.7). Audit sebelumnya (6 Des 2026 pukul 17:36, CSV dengan format tanggal lama) menghasilkan 181 lolos, 0 ERROR, 1 WARN, dan 15 INFO. Seluruh temuan lain identik; selisih satu INFO hanya karena G09b tidak lagi muncul (lihat catatan di bawah tabel).

| Kelompok             | Cakupan                                                                                                                                                                                                   | Lolos |
| -------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----: |
| A. Struktur file     | Kolom sesuai skema, nilai kosong, baris duplikat, spasi berlebih, tanggal bisa di-parse                                                                                                                   |    97 |
| B. Kunci dan relasi  | PK unik, kolom unik, 11 relasi FK tanpa orphan, setiap membership punya riwayat                                                                                                                           |    26 |
| C. Domain dan format | Nilai ENUM, format kode (TRX, MBR, LKR), angka positif, tidak ada tanggal di masa depan                                                                                                                   |    24 |
| D. Transaksi         | Subtotal, total transaksi produk = jumlah detail, total membership dan harian = harga paket, `harga_satuan` = harga master, kategori vs kolom referensi                                                   |    14 |
| E. Membership        | Tanggal akhir > mulai, paket bulanan, tanpa overlap, jenis periode konsisten dengan jeda (perpanjangan ≤ 7 hari, reaktivasi > 7 hari), tanggal daftar = mulai periode pertama                             |     7 |
| F. Kunjungan         | Status vs kolom referensi, kunjungan member di dalam periode, check-out > check-in, loker tidak bentrok, tanggal dan jam transaksi cocok dengan kunjungan, member aktif tidak tercatat sebagai non-member |    11 |
| G. Kualitas data     | Panjang nomor telepon dan pemeriksaan kualitas data lainnya                                                                                                                                               |     2 |

Pemeriksaan lima master data yang sebelumnya tercatat "belum dilakukan" tercakup di sini: relasi ke `pengunjung`, `membership`, `paket`, `produk`, dan `kategori_transaksi` (B03), harga paket pada transaksi membership dan harian (D05a, D06a), `harga_satuan` terhadap master produk (D02), serta kategori terhadap kolom referensi (D04). Seluruhnya lolos.

Pemeriksaan "tanggal transaksi sama dengan tanggal kunjungan" (F06a, 5.241 baris) dan "tanggal transaksi membership sama dengan tanggal mulai periode" (D05c, 3.109 baris) juga lolos dengan parser ketat, sehingga tanggal transaksi terbukti tidak tertukar pada data.

**Temuan yang tersisa:**

| Kode      | Level | Temuan                                                                                                                                                                                                                                                                                                                                             | Keputusan                                                                                                                                                                                                                                                                 |
| --------- | ----- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| D07b      | WARN  | 1 baris: `id_transaksi` 504 (kunjungan 959, 2025-03-01 07:39:00) lebih awal daripada transaksi ber-ID lebih kecil (503, 2025-03-01 08:55:00). Penyebabnya perbaikan pasca-regenerasi (butir 4.5): waktu transaksi 503 dipindah mengikuti kunjungan 960 yang jamnya digeser. Ini kekeliruan kecil yang tidak disengaja (1 dari 8.416 baris, 0,01%). | Diterima dan sengaja dibiarkan (butir 4.6). Data dipertahankan; gunakan `tanggal_transaksi` untuk pengurutan kronologis.                                                                                                                                                  |
| F05b      | INFO  | 4 baris kunjungan non-member oleh pengunjung yang sama pada hari yang sama (959/960 dan 28494/28496).                                                                                                                                                                                                                                              | Disetujui tim (butir 4.6); jam tidak tumpang tindih.                                                                                                                                                                                                                      |
| G01, G01b | INFO  | Total penjualan kumulatif dapat melebihi `stok`. Tidak ada produk yang tidak pernah terjual (31 dari 31 produk terjual).                                                                                                                                                                                                                           | `stok` adalah stok berjalan (butir 4.6).                                                                                                                                                                                                                                  |
| G02       | INFO  | 374 transaksi Belum_Bayar (4,4% dari seluruh transaksi; 10% dari transaksi produk), total Rp18.385.500; semuanya Penjualan Produk.                                                                                                                                                                                                                 | Putuskan sebelum menghitung pendapatan; secara default filter `status_pembayaran == 'Lunas'`.                                                                                                                                                                             |
| G03       | INFO  | 175 dari 1.500 pengunjung tidak punya membership maupun kunjungan non-member; 639 pengunjung pernah berkunjung sebagai non-member lalu menjadi member.                                                                                                                                                                                             | Konsisten dengan asumsi #8 (bagian 6); status pengunjung adalah atribut per kunjungan, bukan per orang.                                                                                                                                                                   |
| G04b      | INFO  | 940 dari 1.500 baris pengunjung adalah kemunculan nama yang tidak unik (560 nama unik). Rinciannya: 435 nama dipakai lebih dari sekali, tersebar pada 1.375 baris.                                                                                                                                                                                 | Nama yang sama tidak selalu orang yang sama. Jangan dedup berdasarkan nama; gunakan `id_pengunjung`. Catatan: teks G04b pada laporan audit 7 Des masih berbunyi "940 nama pengunjung muncul lebih dari sekali"; 940 adalah jumlah baris (1.500 − 560), bukan jumlah nama. |
| G06       | INFO  | Pemeriksaan outlier nominal per kategori (Q3 + 3×IQR).                                                                                                                                                                                                                                                                                             | Tidak ada baris yang ditandai.                                                                                                                                                                                                                                            |
| G07       | INFO  | Data kunjungan berakhir 2026-11-22, tetapi 172 periode membership berakhir setelahnya (tersensor di kanan); 64 periode tidak punya kunjungan sama sekali.                                                                                                                                                                                          | Hati-hati menghitung churn, retensi, dan jumlah kunjungan per periode untuk periode terakhir.                                                                                                                                                                             |
| G08, G08b | INFO  | 35.913 kunjungan member tidak punya `id_pengunjung` dan `id_paket`; harga paket kunjungan member tidak ada di tabel kunjungan.                                                                                                                                                                                                                     | Telusuri lewat `id_riwayat`; ambil harga dari `riwayat_membership.id_paket` (bagian 10).                                                                                                                                                                                  |
| G09       | INFO  | Delimiter CSV tidak seragam antar file.                                                                                                                                                                                                                                                                                                            | Lihat bagian 2.5; script audit mendeteksi delimiter secara otomatis.                                                                                                                                                                                                      |
| G10       | INFO  | Pemasukan 8.350 transaksi (Rp756.741.000); Pengeluaran 66 transaksi (Rp209.195.000); `total_transaksi` selalu positif.                                                                                                                                                                                                                             | Beri tanda negatif pada pengeluaran untuk laba/rugi.                                                                                                                                                                                                                      |

**Perubahan dari audit sebelumnya.** Temuan G09b (format tanggal tidak seragam antar tabel) tidak lagi muncul. Pada CSV 6 Desember temuan itu nyata (dd/mm/yyyy bercampur ISO). Pada CSV 7 Desember semua kolom DATE berformat `%Y-%m-%d` dan `tanggal_transaksi` (DATETIME) `%Y-%m-%d %H:%M:%S`. Pada percobaan pertama audit 7 Desember, G09b sempat muncul karena aturan `audit_data.py` membandingkan string format utuh sehingga DATETIME dianggap berbeda dari DATE. Aturan diperbaiki agar hanya bagian tanggal format yang dibandingkan; pada CSV 6 Desember pemeriksaan ini tetap menandai percampuran format.

Catatan menjalankan audit:

Jalankan script dari folder proyek yang berisi sembilan file `*_clean.csv`. Script akan memilih sembilan tabel utama secara otomatis dan mengabaikan CSV lain, sehingga tidak perlu memindahkan atau menghapus file raw maupun file pendukung.

#Jika file laporan seperti `audit_findings.csv` sedang terkunci karena dibuka di Excel atau editor lain, script akan menyimpan hasil audit ke folder baru dengan timestamp, misalnya `audit_output_20261206_173649`. Tutup file laporan yang sedang terbuka jika ingin menimpa hasil audit sebelumnya.

## 8. Tindak lanjut

- [x] Jalankan `validasi_kualitas_kunjungan.py` pada `kunjungan_clean.csv` final dan perbarui bagian 7. Hasil validasi versi 6 Desember menunjukkan struktur, PK/FK, periode membership, tanggal observasi, jam operasional, durasi, dan loker lolos pemeriksaan. Pemeriksaan pola anomali yang dapat diuji juga lolos. Hasil tren: `pre_expiry_decline` sesuai pada 729/878 riwayat, `penurunan_frekuensi` 24/31 riwayat, dan `peningkatan_frekuensi` 18/28 riwayat. Sebanyak 10 riwayat `kunjungan_tidak_teratur` tidak diuji karena jendela observasi tidak mencukupi.
- [x] Periksa apakah tanggal transaksi dapat tertukar (`dayfirst=True` atau `format='mixed'` pada kolom ISO). Terbukti pada data: audit independen dengan parser ketat meloloskan F06a (5.241 baris) dan D05c (3.109 baris). Pemeriksaan kode `transaksi.py` dan `validasi_keselarasan_regenerasi.py`
- [x] Audit lintas lima master data: `id_pengunjung`, `id_membership`, `id_paket`, harga paket, `id_produk` dan `harga_satuan`, serta `id_kategori` (bagian 7.2).
- [x] Putuskan temuan D07b: dipertahankan sebagai pengecualian yang sudah didokumentasikan. `id_transaksi` 503 tetap memiliki waktu 08:55, sedangkan `id_transaksi` 504 memiliki waktu 07:39. ID tidak ditukar karena urutan ID tidak harus mencerminkan urutan waktu transaksi. Penyebabnya kekeliruan kecil yang tidak disengaja saat perbaikan pasca-regenerasi (butir 4.5 dan 4.6); warning dibiarkan tampil pada audit.
- [x] Periksa bentrok kunjungan secara otomatis menggunakan `validasi_bentrok_kunjungan.py`. Hasil pemeriksaan pada 37.413 kunjungan menunjukkan 0 waktu invalid, 0 bentrok penggunaan loker, dan 0 bentrok waktu pengunjung.
- [ ] Integrasikan pemeriksaan bentrok pengunjung dan penggunaan loker ke `audit_data.py` agar pemeriksaan tersebut menjadi bagian dari audit utama, bukan hanya dijalankan melalui validator terpisah.
- [x] Selaraskan kamus data final dengan data dan ERD. Perbaikan mencakup:
  - Penambahan `id_detail_transaksi` sebagai primary key pada `detail_transaksi_clean.csv`.
  - Penyesuaian ENUM status pembayaran agar menggunakan `Belum_Bayar` sesuai data dan kamus.
  - Penyesuaian ENUM kategori produk agar konsisten dengan `Makanan` dan `Minuman`.
  - Penyesuaian ukuran VARCHAR pada atribut yang sebelumnya berbeda.
  - Penyesuaian nullable `id_produk` pada Detail_Transaksi menjadi Not Null.
  - Perbaikan salah ketik pada atribut `tanggal_mulai` dan `nomor_kartu`.
- [x] Putuskan format `no_telp`: angka 0 di depan tidak dipulihkan. Nomor telepon dipertahankan sesuai CSV final, yaitu 11 digit tanpa angka 0 di depan, dan disimpan sebagai teks.
- [x] Konfirmasi ke AE: apakah 23,5% kelompok renewal yang ikut mengalami penurunan dapat diterima, atau perlu ditekan (butuh regenerasi metadata, riwayat, kunjungan, transaksi, dan detail).
- [x] Konfirmasi ke FS: atribut `jenis_periode`.
- [x] Seragamkan format tanggal seluruh CSV ke `yyyy-mm-dd` (`tanggal_transaksi`: `yyyy-mm-dd HH:MM:SS`), sesuai revisi backend (bagian 4.7). Generator `kunjungan.py`, `riwayat_membership.py`, dan `transaksi.py` sudah diperiksa.
- [x] Jalankan ulang `audit_data.py` dan `validasi_kualitas_kunjungan.py` pada CSV 7 Desember. Hasil sama dengan CSV 6 Desember (bagian 7).
- [x] Jalankan ulang `validasi_kualitas_riwayat.py`, `validasi_keselarasan_regenerasi.py`, `validasi_bentrok_kunjungan.py`, dan `cek_decline_metadata.py` pada CSV 7 Desember. Hasil: 0 error dan 0 warning; 41/41 lulus; 0 bentrok; angka churn dan penurunan identik dengan README (bagian 4.7 dan 7.1).
- [x] Perbaiki G09b di `audit_data.py`: hanya bagian tanggal format yang dibandingkan, sehingga DATE dan DATETIME tidak lagi dianggap tidak seragam (bagian 7.2).
- [x] Jalankan ulang `audit_data.py` setelah perbaikan G09b dan simpan hasilnya sebagai hasil resmi: audit 7 Des 2026 pukul 10:08 menghasilkan 181 lolos, 0 ERROR, 1 WARN, 14 INFO.
- [ ] Tahap berikutnya: pelabelan (fitur dan target churn, definisi pada bagian 2.4) dan pembagian train/test.

## Prinsip kerja: jangan lanjut ke simulasi jika masih ada error pada audit master; jangan menghapus atau melewati validasi agar data terlihat lulus; jika satu tabel induk diregenerasi, regenerasi tabel turunan yang terdampak dan ulangi audit relasinya.

## 9. Urutan menjalankan (reproduksi)

1. `Riwayat membership.py` lalu `validasi_kualitas_riwayat.py` (menghasilkan `riwayat_membership_clean.csv` dan `simulation_metadata.csv`).
2. `kunjungan.py` lalu `validasi_kualitas_kunjungan.py` (menghasilkan `kunjungan_clean.csv` dan `.xlsx`; tutup file di Excel sebelum menjalankan agar tidak terjadi `PermissionError`).
3. `transaksi.py` (menghasilkan `transaksi_clean.csv` dan `.xlsx`, serta `detail_transaksi_clean.csv`).
4. `validasi_keselarasan_regenerasi.py` dan `validasi_bentrok_kunjungan.py`.
5. `cek_decline_metadata.py` untuk statistik churn dan penurunan.
6. Perbaikan pasca-regenerasi pada CSV final (butir 4.5). Perbaikan ini dilakukan pada file hasil, bukan di generator, sehingga menjalankan ulang langkah 1 sampai 3 akan mengembalikan kondisi sebelum perbaikan; ulangi perbaikan atau masukkan ke generator.
7. `python konversi_tanggal_iso.py <folder_csv> <folder_hasil>` mengubah tanggal `riwayat_membership`, `kunjungan`, dan `transaksi` ke ISO (butir 4.7). Jalankan sebelum audit, lalu gunakan folder hasil untuk langkah berikutnya.
8. `python audit_data.py <folder berisi sembilan file *_clean.csv>` (menghasilkan folder `audit_output` berisi `audit_report.md`, `audit_findings.csv`, dan `rows/`). Skrip menerima folder atau file zip.

---

## 10. Panduan memakai data (wrangling dan EDA)

### 10.1 Relasi antar tabel

- `pengunjung` 1—0..1 `membership`; `membership` 1—N `riwayat_membership` (satu baris = satu periode); `paket` 1—N `riwayat_membership` dan `kunjungan`.
- Kunjungan **Membership**: terisi `id_riwayat`; `id_pengunjung` dan `id_paket` kosong. Untuk mengetahui orangnya: `kunjungan.id_riwayat` → `riwayat_membership.id_membership` → `membership.id_pengunjung` → `pengunjung`. Paket member ada di `riwayat_membership.id_paket`.
- Kunjungan **Non-Membership**: terisi `id_pengunjung` dan `id_paket` (paket harian); `id_riwayat` kosong.
- `transaksi`: kategori Membership memakai `id_riwayat`; Kunjungan Harian dan Penjualan Produk memakai `id_kunjungan`; Pengeluaran tanpa referensi.
- Penjualan Produk memiliki rincian di `detail_transaksi`. Setiap baris detail diidentifikasi menggunakan `id_detail_transaksi` sebagai **primary key**. Kombinasi `id_transaksi` dan `id_produk` merupakan kunci alami yang unik berdasarkan audit B01.

### 10.2 Contoh memuat data

```python
import pandas as pd

D = "data_clean/"   # folder berisi sembilan file *_clean.csv

def baca(nama, sep=";", **kw):
    return pd.read_csv(f"{D}{nama}_clean.csv", sep=sep, encoding="utf-8-sig", **kw)

pengunjung = baca("pengunjung", dtype={"no_telp": str})      # nomor telepon sebagai teks
membership = baca("membership", sep=",")
paket      = baca("paket", sep=",")
kategori   = baca("kategori_transaksi", sep=",")
produk     = baca("produk", sep=",")
riwayat    = baca("riwayat_membership")
kunjungan  = baca("kunjungan")
transaksi  = baca("transaksi")
detail     = baca("detail_transaksi")

# Semua tanggal sudah ISO; tetap tulis format eksplisit (jangan pakai dayfirst atau format="mixed")
riwayat["tanggal_mulai"]       = pd.to_datetime(riwayat["tanggal_mulai"], format="%Y-%m-%d")
riwayat["tanggal_akhir"]       = pd.to_datetime(riwayat["tanggal_akhir"], format="%Y-%m-%d")
membership["tanggal_daftar"]   = pd.to_datetime(membership["tanggal_daftar"], format="%Y-%m-%d")
kunjungan["tanggal_kunjungan"] = pd.to_datetime(kunjungan["tanggal_kunjungan"], format="%Y-%m-%d")
transaksi["tanggal_transaksi"] = pd.to_datetime(transaksi["tanggal_transaksi"], format="%Y-%m-%d %H:%M:%S")

# ID yang boleh kosong: jadikan integer nullable agar tidak terbaca 285.0
for df, cols in [(kunjungan, ["id_pengunjung", "id_riwayat", "id_paket"]),
                 (transaksi, ["id_riwayat", "id_kunjungan"])]:
    for c in cols:
        df[c] = df[c].astype("Int64")

# Kunjungan member lengkap dengan identitas orangnya
kunjungan_member = (
    kunjungan[kunjungan["status_pengunjung"] == "Membership"]
    .drop(columns=["id_pengunjung", "id_paket"])
    .merge(riwayat[["id_riwayat", "id_membership", "id_paket"]], on="id_riwayat")
    .merge(membership[["id_membership", "id_pengunjung"]], on="id_membership")
)
```

### 10.3 Hal yang perlu diperhatikan

- **Pendapatan.** 374 transaksi produk berstatus `Belum_Bayar`; filter `status_pembayaran == "Lunas"` untuk pendapatan, kecuali diputuskan lain.
- **Laba/rugi.** `total_transaksi` selalu positif; beri tanda negatif pada kategori berjenis Pengeluaran.
- **Urutan waktu transaksi.** Urutkan dengan `tanggal_transaksi`, bukan `id_transaksi` (ada satu pasangan yang tidak urut, butir D07b).
- **Data tersensor.** Kunjungan berhenti 22 Nov 2026; 172 periode berakhir setelahnya. Label churn untuk periode yang jatuh tempo setelah 15 Nov 2026 tanpa lanjutan adalah belum diketahui (NULL), jangan dianggap churn atau renewal (definisi di 2.4).
- **Orang yang sama di dua jalur.** 639 pengunjung berkunjung sebagai non-member lalu menjadi member. Kunjungan non-member selalu sebelum tanggal daftar, jadi untuk fitur prediksi churn pakai kunjungan Membership pada periode yang bersangkutan.
- **Nama bukan kunci.** Dari 1.500 pengunjung hanya ada 560 nama unik; 940 baris adalah kemunculan nama yang tidak unik (435 nama dipakai lebih dari sekali). Nama yang sama tidak selalu orang yang sama; pakai `id_pengunjung`.
- **`stok`** bukan stok awal dan tidak cocok dengan total penjualan; jangan dipakai untuk analisis ketersediaan.
- **Label belum ada di CSV.** Label churn, kategori keaktifan, penurunan, dan anomali berasal dari perhitungan atau metadata (`simulation_metadata.csv`), bukan kolom pada sembilan tabel. Pelabelan fitur dan target adalah tahap berikutnya.

---

## 11. Keterbatasan

- Dataset bersifat sintetis; pola perilaku dan proporsi churn merupakan hasil parameter simulasi, bukan bukti perilaku member gym yang sebenarnya.
- Angka churn aktual (34,6%) berbeda dari estimasi kasar (±26%) karena jumlah periode lebih sedikit dari estimasi.
- Anomali "kunjungan tidak teratur" dan "jeda kunjungan panjang" sulit diamati pada member dengan kunjungan sangat sedikit, terutama profil yang jarang aktif. Sebagian riwayat `kunjungan_tidak_teratur` juga tidak dapat diuji karena jendela observasi tidak mencukupi.
- Audit independen memeriksa konsistensi internal dan relasi antartabel, **bukan** kesesuaian dengan Parameter Final V2. Item berstatus "Belum diverifikasi" pada bagian 3 tetap terbuka.
- Beberapa perbaikan pasca-regenerasi (butir 4.5) dilakukan langsung pada CSV final. Jika tabel diregenerasi menggunakan generator yang belum diperbarui, perubahan tersebut berpotensi hilang dan perlu diterapkan kembali.
- Kolom `stok` tidak dapat dipakai untuk analisis ketersediaan karena merepresentasikan stok berjalan, bukan stok awal dan tidak disertai tabel mutasi.
- Nomor telepon (`no_telp`) disimpan sebagai teks tanpa angka 0 di depan, sesuai keputusan pada bagian 6.
- Delimiter tidak seragam antarfile (`,` atau `;`) sehingga setiap file memerlukan pengaturan pembacaan masing-masing (bagian 2.5). Format tanggal sudah seragam (ISO) sejak 7 Desember (bagian 4.7).
- Bukti pengurangan peluang renewal sebesar 10–25 pp bersifat tidak langsung, yaitu berdasarkan selisih peluang churn dengan dan tanpa penurunan.
