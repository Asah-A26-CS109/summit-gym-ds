# Summit Gym — Analytics Dashboard

## 1. Deskripsi

Summit Gym Analytics Dashboard merupakan dashboard analitik interaktif berbasis Streamlit yang dikembangkan oleh Learning Path Data Science, tim Asah A26-CS109.

Dashboard ini digunakan untuk menyajikan hasil pengolahan dan analisis data dalam bentuk indikator bisnis, grafik, dan visualisasi yang membantu pemantauan aktivitas operasional serta mendukung pengambilan keputusan bisnis Summit Gym.

## 2. Akses Dashboard

Dashboard telah tersedia secara online dan dapat diakses melalui browser tanpa menjalankan kode secara lokal.

**Live Dashboard:**  
https://summitgymdashboard.streamlit.app/

Dashboard juga dapat diakses melalui menu analitik pada aplikasi web Summit Gym.

## 3. Fitur dan Halaman Dashboard

| Halaman | Deskripsi |
| --- | --- |
| Overview | Menampilkan ringkasan indikator utama dan gambaran umum kondisi bisnis Summit Gym. |
| Membership | Menampilkan analisis keanggotaan, status member, paket membership, dan perkembangan membership. |
| Kunjungan | Menampilkan analisis jumlah, frekuensi, dan pola kunjungan pengunjung gym. |
| Pendapatan | Menampilkan analisis pendapatan dan perkembangan transaksi bisnis. |
| Churn & Renewal | Menampilkan analisis churn dan perpanjangan membership berdasarkan data yang tersedia. |
| Perubahan Aktivitas | Menampilkan perubahan pola aktivitas member sebagai bahan pemantauan keterlibatan member. |

Dashboard menyediakan visualisasi data dan filter yang dapat digunakan sesuai kebutuhan analisis pada masing-masing halaman.

## 4. Struktur Folder

summit_gym_dashboard/
- .streamlit/
- assets/
- components/
- mock/
- pages/
  - overview.py
  - membership.py
  - kunjungan.py
  - pendapatan.py
  - churn.py
  - perubahan_aktivitas.py
- services/
  - api.py
  - data.py
  - metrik.py
  - test
- .gitignore
- app.py
- requirements.txt
- README.md

### Deskripsi Komponen

| File / Folder | Fungsi |
| --- | --- |
| [.streamlit/](./.streamlit/) | Konfigurasi aplikasi Streamlit. |
| [assets/](./assets/) | Penyimpanan aset visual pendukung dashboard. |
| [components/](./components/) | Komponen antarmuka dan visualisasi yang dapat digunakan kembali. |
| [mock/](./mock/) | Penyimpanan mock data untuk kebutuhan pengembangan dan pengujian. |
| [pages/](./pages/) | Source code masing-masing halaman dashboard. |
| [services/api.py](./services/api.py) | Mengatur mekanisme pengambilan data melalui API atau mock data sesuai konfigurasi. |
| [services/data.py](./services/data.py) | Mengatur pemrosesan data untuk kebutuhan dashboard. |
| [services/metrik.py](./services/metrik.py) | Mendukung perhitungan metrik dan indikator bisnis. |
| [app.py](./app.py) | Entry point aplikasi serta konfigurasi navigasi dashboard. |
| [requirements.txt](./requirements.txt) | Daftar dependensi yang diperlukan untuk menjalankan dashboard. |
| .gitignore | Mengatur file yang tidak disertakan dalam version control. |

## 5. Teknologi yang Digunakan

- Python
- Streamlit
- Pandas
- Requests
- Streamlit Community Cloud
- GitHub

Dependensi lengkap tersedia pada file requirements.txt.

## 6. Sumber dan Pengelolaan Data

Dashboard mendukung pengambilan data melalui API dan penggunaan mock data berdasarkan konfigurasi aplikasi.

Mock data digunakan sebagai alternatif untuk kebutuhan pengembangan dan pengujian dashboard. Pengolahan data dan perhitungan indikator bisnis dilakukan melalui modul services sebelum hasilnya ditampilkan pada halaman dashboard.

Dataset serta dokumentasi proses pengolahan data tersedia pada repository Summit Gym Dataset dan notebook Data Science.

## 7. Akses dan Petunjuk Penggunaan Dashboard

Dashboard Summit Gym telah di-deploy melalui Streamlit Community Cloud dan dapat diakses langsung melalui browser tanpa instalasi maupun menjalankan kode secara lokal.

Link Dashboard:
https://summitgymdashboard.streamlit.app/

Dashboard juga dapat diakses melalui menu analitik pada aplikasi web Summit Gym.
1. Buka tautan dashboard melalui browser.
2. Pilih halaman analisis melalui menu navigasi.
3. Amati indikator bisnis, grafik, dan informasi yang ditampilkan.
4. Berpindah ke halaman lainnya untuk melakukan eksplorasi data lebih lanjut.

Pengguna tidak perlu menginstal Python atau menjalankan kode secara lokal untuk mengakses dashboard yang telah di-deploy.

## 8. Menjalankan Dashboard Secara Lokal

Bagian ini ditujukan untuk kebutuhan pengembangan dan pemeliharaan aplikasi.

### Clone Repository

    git clone https://github.com/Asah-A26-CS109/summit-gym-ds.git
    cd summit-gym-ds/summit_gym_dashboard

### Instalasi Dependensi

    pip install -r requirements.txt

### Menjalankan Aplikasi

    streamlit run app.py

Dashboard dapat diakses melalui alamat localhost yang ditampilkan oleh Streamlit.

### Konfigurasi Aplikasi

Konfigurasi sumber data dapat disesuaikan melalui Streamlit Secrets.

Gunakan USE_MOCK = true apabila ingin menjalankan dashboard menggunakan mock data.

Apabila menggunakan API, konfigurasi akses harus disesuaikan dengan layanan yang digunakan oleh tim.

Informasi sensitif seperti API key, token, dan kredensial tidak boleh disimpan dalam repository publik.

## 9. Validasi Dashboard

Validasi dashboard dilakukan dengan memperhatikan aspek berikut:

- Konsistensi indikator bisnis dengan hasil analisis data.
- Kesesuaian grafik dan visualisasi dengan kebutuhan analisis.
- Kejelasan informasi yang ditampilkan.
- Kemudahan navigasi dan penggunaan filter.
- Kesesuaian perhitungan metrik dengan definisi bisnis.
- Fungsionalitas dan aksesibilitas dashboard.

Dokumentasi analisis dan validasi data tersedia pada notebook Data Science.

## 10. Repositori dan Dokumentasi Terkait

- [Summit Gym Data Science Repository](https://github.com/Asah-A26-CS109/summit-gym-ds)
- [Summit Gym Dataset Repository](https://github.com/Asah-A26-CS109/summit-gym-dataset)
- [Data Science Notebooks](../notebooks/)
- [Data Dictionary](../data_dictionary/)
- [Exploratory Data Analysis](../notebooks/05_EDA_SG.ipynb)
- [Data Validation](../notebooks/06_Validasi_Data%20Science.ipynb)

## 11. Cakupan Pengembangan

Dashboard dikembangkan sebagai bagian dari solusi Data Science untuk menyajikan hasil analisis data secara interaktif, mendukung pemantauan indikator bisnis, dan membantu pengambilan keputusan berdasarkan data.
