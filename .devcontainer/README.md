# Summit Gym — Development Container

## 1. Deskripsi

Folder ini berisi konfigurasi Development Container yang digunakan untuk menyediakan lingkungan pengembangan yang konsisten bagi proyek Summit Gym Data Science.

Konfigurasi ini mendukung pengembangan dan pengujian dashboard Streamlit melalui GitHub Codespaces maupun Visual Studio Code dengan Dev Containers.

## 2. Struktur Folder

| File | Deskripsi |
| --- | --- |
| [devcontainer.json](./devcontainer.json) | File konfigurasi lingkungan pengembangan, instalasi dependensi, ekstensi, startup aplikasi, dan port forwarding. |

## 3. Konfigurasi Environment

| Komponen | Konfigurasi |
| --- | --- |
| Environment | Python 3 |
| Python Version | Python 3.11 |
| Base Image | Microsoft Dev Containers Python (Bookworm) |
| Editor Extension | Python dan Pylance |
| Framework | Streamlit |
| Application Entry Point | summit_gym_dashboard/app.py |
| Application Port | 8501 |
| Development Platform | GitHub Codespaces / VS Code Dev Containers |

## 4. Fungsi Development Container

- Menyediakan lingkungan pengembangan yang konsisten.
- Mendukung instalasi dependensi sesuai konfigurasi yang tersedia.
- Mempermudah pengembangan dan pengujian dashboard.
- Menjalankan aplikasi Streamlit secara otomatis melalui konfigurasi startup.
- Menyediakan akses preview aplikasi melalui port 8501.

## 5. Petunjuk Penggunaan

1. Buka repository Summit Gym Data Science melalui GitHub.
2. Pilih menu Code > Codespaces.
3. Buat Codespace pada branch main.
4. Tunggu proses konfigurasi lingkungan pengembangan.
5. Pastikan seluruh dependensi dashboard telah terinstal.
6. Akses preview aplikasi melalui port 8501.

## 6. Akses Dashboard Online

Development Container disediakan untuk kebutuhan pengembangan dan pengujian, bukan sebagai metode utama untuk mengakses dashboard.

Dashboard Summit Gym telah di-deploy melalui Streamlit Community Cloud dan dapat diakses langsung melalui browser tanpa menjalankan kode secara lokal.

- [Live Dashboard Summit Gym](https://summitgymdashboard.streamlit.app/)
- [Source Code Dashboard](../summit_gym_dashboard/)
