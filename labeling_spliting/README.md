DOKUMENTASI DATA LABELING DAN TRAIN-TEST SPLITTING PROYEK SUMMIT GYM
Peran: Data Scientist Versi: Berdasarkan Parameter Final Synthetic Data
Generator V2 (Revisi 7 Desember 2026)

====================================================================== 1.
TUJUAN DAN BATASAN PEKERJAAN
======================================================================

Dokumen ini menjelaskan proses data labeling dan train-test splitting
untuk kebutuhan serah terima dataset kepada AI Engineer (AE).

Cakupan pekerjaan Data Scientist pada tahap ini: 1. Membuat target label
churn/renewal berdasarkan parameter proyek. 2. Memvalidasi hasil
labeling. 3. Memisahkan data berlabel dan data yang outcome-nya belum
diketahui. 4. Membagi data berlabel menjadi train dan test. 5.
Memvalidasi hasil splitting dan menyiapkan file untuk handoff.

Di luar cakupan dokumen ini: - Feature engineering. - Pemilihan
algoritma/model. - Training dan tuning model. - Evaluasi performa
model. - Deployment.

======================================================================
2. SUMBER DATA
======================================================================

Dataset utama yang digunakan: - riwayat_membership_clean.csv

Kolom pada dataset riwayat membership: - id_riwayat - id_membership -
id_paket - tanggal_mulai - tanggal_akhir - jenis_periode

Unit analisis: Satu baris merepresentasikan satu periode membership.

Satu id_membership dapat memiliki beberapa periode membership, misalnya
periode baru, perpanjangan, dan reaktivasi.

Jumlah data awal: - Total periode membership : 3.109 baris - Jumlah
member unik : 1.000 member

File sumber clean tidak ditimpa atau diubah. Hasil labeling disimpan
sebagai file baru.

======================================================================
3. ATURAN DATA LABELING
======================================================================

Acuan: Bagian 13 - Supervised Learning pada dokumen
“Data_Parameters_Summit_Gym_V2.txt”.

Tujuan supervised learning: - Prediksi risiko churn. - Jenis masalah:
Binary Classification. - Unit analisis: per periode membership. - Titik
prediksi: H-7. - Batas pengamatan outcome: H+7.

Definisi label:

Label 0 = RENEWAL Periode membership berikutnya dengan id_membership
yang sama dimulai pada H+1 sampai H+7 setelah tanggal_akhir periode
sebelumnya.

Label 1 = CHURN Tidak ada periode lanjutan sampai H+7, atau periode
berikutnya dimulai pada H+8 sampai H+60.

Label NULL = OUTCOME BELUM DIKETAHUI Tanggal jatuh tempo periode berada
setelah 15 November 2026 sehingga outcome sampai H+7 belum dapat diamati
secara penuh pada akhir observasi 22 November 2026.

Catatan: - Reaktivasi tidak mengubah label churn pada periode
sebelumnya. - Member yang kembali melalui reaktivasi tetap dihitung
churn pada periode sebelumnya apabila kembali setelah jendela renewal
H+1 sampai H+7. - Label dibuat berdasarkan urutan periode untuk
id_membership yang sama. - Kolom next_start digunakan sebagai informasi
bantu untuk menentukan label. Kolom ini bukan fitur prediksi dan tidak
boleh digunakan sebagai input model karena mengandung informasi periode
berikutnya. - Batas tanggal observasi yang digunakan dalam script adalah
22 November 2026. - Batas tanggal jatuh tempo untuk outcome penuh adalah
15 November 2026.

======================================================================
4. HASIL DATA LABELING
======================================================================

File output: riwayat_membership_labeled.csv

Jumlah data: - Total baris : 3.109 - Renewal (label 0) : 1.898
(61,05%) - Churn (label 1) : 1.004 (32,29%) - Belum diketahui (NULL) :
207 (6,66%)

Hasil tersebut sesuai dengan jumlah outcome aktual yang dicantumkan
dalam Parameter Final Synthetic Data Generator V2.

Kolom tambahan hasil labeling: - next_start : tanggal mulai periode
berikutnya untuk member yang sama, jika periode berikutnya tersedia dan
teramati. - label_churn : target label dengan nilai 0, 1, atau NULL.

Makna kolom utama: - id_riwayat : identitas unik periode membership. -
id_membership: identitas member/membership yang menghubungkan beberapa
periode milik member yang sama. - id_paket : identitas paket yang
digunakan. - tanggal_mulai: tanggal awal periode membership. -
tanggal_akhir: tanggal akhir periode membership. - jenis_periode:
kategori periode (baru, perpanjangan, reaktivasi). - next_start :
informasi bantu untuk pelabelan, bukan fitur model. - label_churn :
target supervised learning.

Validasi labeling: Distribusi hasil script sama dengan distribusi yang
diharapkan: 1.898 renewal, 1.004 churn, dan 207 NULL. Total tetap 3.109
baris.

======================================================================
5. ATURAN TRAIN-TEST SPLITTING
======================================================================

Data dengan label NULL dipisahkan terlebih dahulu karena belum memiliki
outcome yang dapat digunakan untuk supervised training/evaluasi.

Jumlah data berlabel: - 2.902 baris

Jumlah data belum berlabel: - 207 baris

Strategi splitting: - Metode: StratifiedGroupKFold - Jumlah fold: 5 -
Shuffle: True - Random seed: 42 - Fold pertama digunakan sebagai test
set. - Empat fold sisanya digunakan sebagai train set.

Target proporsi: - Train sekitar 80% - Test sekitar 20%

Alasan penggunaan grouping: Satu id_membership dapat memiliki beberapa
periode membership. Grouping berdasarkan id_membership memastikan
seluruh periode dari member yang sama hanya berada di salah satu
kelompok, yaitu train atau test. Dengan demikian, tidak ada member yang
muncul pada kedua kelompok.

Alasan stratifikasi: Stratifikasi membantu mempertahankan proporsi kelas
label churn dan renewal agar distribusi kelas train dan test tetap
mendekati distribusi data berlabel secara keseluruhan.

Catatan untuk AI Engineer: Pembagian ini dilakukan pada tingkat
member/group, bukan random per baris. Karena jumlah dan komposisi grup
berbeda, proporsi aktual tidak harus tepat 80:20. Hasil aktual tetap
perlu diperhatikan saat interpretasi evaluasi model.

======================================================================
6. HASIL TRAIN-TEST SPLITTING
======================================================================

Hasil aktual dari eksekusi train_test_split.py:

Total data berlabel : 2.902 Train : 2.323 baris (80,05%) Test : 579
baris (19,95%) Unlabeled : 207 baris

Distribusi label TRAIN: - Renewal (0): 1.520 (65,43%) - Churn (1) : 803
(34,57%)

Distribusi label TEST: - Renewal (0): 378 (65,28%) - Churn (1) : 201
(34,72%)

Jumlah member: - Member pada train: 741 - Member pada test : 191 -
Member overlap : 0

Validasi: - Tidak ditemukan id_membership yang muncul di train dan
test. - Proporsi label train dan test relatif konsisten. - Total data
train + test + unlabeled = 2.323 + 579 + 207 = 3.109.

======================================================================
7. FILE OUTPUT DAN STRUKTUR FOLDER
======================================================================

File yang dihasilkan:

1.  riwayat_membership_labeled.csv Dataset riwayat membership yang telah
    memiliki label churn/renewal atau NULL.

2.  split_result/train.csv Dataset berlabel untuk kelompok training.

3.  split_result/test.csv Dataset berlabel untuk kelompok testing.

4.  split_result/unlabeled.csv Dataset dengan label NULL yang dipisahkan
    dari train dan test.

Catatan teknis: - CSV disimpan menggunakan separator titik koma (;). -
File clean asli dipertahankan. - Kolom next_start dihapus dari train.csv
dan test.csv karena hanya digunakan untuk menentukan label dan tidak
boleh menjadi fitur model. - File unlabeled.csv disimpan terpisah untuk
mempertahankan data yang belum memiliki outcome.

======================================================================
8. CATATAN PENTING UNTUK AI ENGINEER
======================================================================

1.  Target prediksi adalah label_churn:

    - 0 = renewal
    - 1 = churn

2.  Baris dengan label NULL tidak termasuk train maupun test. Jangan
    memperlakukan NULL sebagai kelas ketiga untuk model binary
    classification.

3.  id_membership dan id_riwayat merupakan kolom identifikasi. Keduanya
    dipertahankan pada file hasil untuk kebutuhan penelusuran dan
    pengelompokan, bukan otomatis dijadikan fitur model.

4.  next_start merupakan informasi masa depan yang dipakai untuk
    membentuk label. Kolom ini dihapus dari train.csv dan test.csv untuk
    mencegah target leakage.

5.  Titik prediksi yang ditetapkan parameter adalah H-7. Fitur yang
    digunakan model harus merepresentasikan informasi yang tersedia
    paling lambat pada H-7. Pastikan tidak ada informasi setelah titik
    prediksi yang masuk sebagai fitur.

6.  Unit analisis adalah periode membership. Satu member dapat memiliki
    lebih dari satu periode, tetapi seluruh periode milik member
    tersebut telah ditempatkan hanya pada satu kelompok train atau test.

7.  Data sintetis ini menggambarkan pola sesuai parameter simulasi dan
    tidak membuktikan pola perilaku member gym sebenarnya.

8.  Dokumen ini mencatat hasil labeling dan splitting yang telah
    dijalankan. Tahapan feature engineering, modeling, dan evaluasi
    merupakan pekerjaan lanjutan di luar cakupan Data Scientist pada
    tahap ini.

======================================================================
9. RINGKASAN HANDOFF
======================================================================

Status pekerjaan Data Scientist: - Data labeling : Selesai - Validasi
distribusi label : Selesai - Pemisahan data NULL : Selesai - Train-test
splitting : Selesai - Validasi distribusi split : Selesai - Validasi
member overlap : Selesai

File utama untuk AI Engineer: - split_result/train.csv -
split_result/test.csv - split_result/unlabeled.csv

Target label: label_churn

Metode splitting: StratifiedGroupKFold, 5 folds, random_state=42, fold
pertama sebagai test set.

Hasil akhir: 2.323 train + 579 test + 207 unlabeled = 3.109 total baris.

======================================================================
AKHIR DOKUMENTASI
======================================================================
