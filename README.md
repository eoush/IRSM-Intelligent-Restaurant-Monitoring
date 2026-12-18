# IRSM — Dokumentasi Backend dan Panduan Integrasi

**Nama Proyek:** Intelligent Restaurant Service Monitoring (IRSM)  
**Backend:** FastAPI, SQLAlchemy, PostgreSQL  
**Machine Learning:** Prediksi Waktu Tunggu Pelanggan  
**Status:** Fondasi backend dan integrasi ML sudah berjalan. Integrasi CV dan Frontend masih dalam proses.

---

## 1. Tentang Proyek

Intelligent Restaurant Service Monitoring (IRSM) merupakan sistem pemantauan operasional restoran yang dirancang untuk membantu memantau kondisi restoran, aktivitas pelanggan, okupansi meja, serta memprediksi waktu tunggu pelanggan.

Sistem ini menghubungkan beberapa komponen utama:

- Computer Vision (CV)
- Machine Learning (ML)
- Backend API
- Database PostgreSQL
- Frontend Dashboard

Backend berfungsi sebagai pusat penghubung antara hasil pemrosesan CV, model ML, database, dan frontend.

## 2. Progres Pengerjaan Proyek

### A. Fitur yang sudah dibuat dan diuji

| Komponen | Status |
|---|---|
| Fondasi FastAPI | Selesai |
| Koneksi PostgreSQL | Berhasil diuji |
| Restaurant API | Berhasil diuji |
| Table API | Berhasil diuji |
| Waiter API | Berhasil diuji |
| Customer Event API | Berhasil diuji |
| Occupancy Snapshot API | Berhasil diuji |
| Prediction API | Berhasil diuji |
| Integrasi package ML asli | Berhasil diuji |
| Pemuatan model ML | Berhasil diuji |
| Prediksi waktu tunggu | Berhasil diuji |
| Penyimpanan hasil prediksi ke database | Berhasil diuji |
| Analytics API | Berhasil diuji |
| VideoJob Model | Selesai |
| Video Upload API | Berhasil diuji |
| Migration tabel video_jobs | Berhasil diterapkan |

### B. Fitur yang masih perlu dikerjakan

| Komponen | Status |
|---|---|
| Integrasi video upload dengan CV | Belum |
| Integrasi hasil CV ke backend | Belum |
| Penyimpanan hasil CV ke database | Belum |
| Integrasi hasil CV dengan ML | Belum |
| Integrasi frontend dengan backend | Belum |
| Pengujian keseluruhan sistem | Belum |
| Persiapan deployment | Belum |

**Catatan:** Saat ini endpoint upload video hanya menyimpan file dan membuat data VideoJob dengan status `pending`. Sistem belum menjalankan pemrosesan CV secara otomatis.

---

## 3. Struktur Folder Backend

```text
backend/
├── alembic/
│   └── versions/
│       └── d2d195a743ed_create_video_jobs_table.py
├── app/
│   ├── api/
│   │   ├── analytics.py
│   │   ├── customer_event.py
│   │   ├── occupancy_snapshot.py
│   │   ├── prediction.py
│   │   ├── restaurant.py
│   │   ├── table.py
│   │   ├── video_job.py
│   │   └── waiter.py
│   ├── database/
│   ├── models/
│   ├── schemas/
│   ├── services/
│   │   ├── ml_service.py
│   │   └── video_service.py
│   └── main.py
├── ml_package/
│   └── restaurant_ml_analytics/
├── storage/
│   └── videos/
├── alembic.ini
├── requirements.txt
└── .env.example
```

Selain folder backend, terdapat folder `restaurant_ml_analytics_package` yang berisi package ML asli beserta referensi pengujiannya.

---

## 4. Kebutuhan Sistem

Sebelum menjalankan backend, pastikan sudah tersedia:

- Python 3.11 (direkomendasikan agar sesuai dengan environment pengembangan).
- PostgreSQL.
- pip.
- Conda atau Python Virtual Environment.

Backend sebelumnya dikembangkan dan diuji menggunakan Ubuntu. Backend juga dapat dijalankan pada Windows dan macOS dengan penyesuaian konfigurasi.

---

## 5. Cara Instalasi Backend

### Langkah 1 — Ekstrak folder proyek

Ekstrak ZIP backend ke direktori kerja masing-masing.

Buka terminal pada folder `backend`.

### Langkah 2 — Membuat environment Python

Jika menggunakan Conda:

```bash
conda create -n irsm-backend python=3.11
conda activate irsm-backend
```

Jika menggunakan Python Virtual Environment:

```bash
python -m venv .venv
```

Aktivasi pada Ubuntu:

```bash
source .venv/bin/activate
```

Aktivasi pada Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### Langkah 3 — Instalasi dependensi

```bash
pip install -r requirements.txt
```

Pastikan Alembic dan python-multipart juga tersedia:

```bash
pip install alembic python-multipart
```

Jika package ML memiliki file requirements sendiri, periksa dependensi tambahannya dan instal jika diperlukan.

---

## 6. Konfigurasi Database PostgreSQL

Buat database PostgreSQL dengan nama:

```sql
CREATE DATABASE restaurant_monitoring;
```

Gunakan user PostgreSQL yang memiliki hak akses terhadap database tersebut.

Selanjutnya, buat file `.env` di folder utama backend berdasarkan `.env.example`.

Contoh konfigurasi:

```env
DATABASE_URL=postgresql://USER:PASSWORD@localhost:5432/restaurant_monitoring

ML_PACKAGE_ROOT=/absolute/path/to/backend/ml_package/restaurant_ml_analytics
```

Sesuaikan:
- `USER` dengan username PostgreSQL.
- `PASSWORD` dengan password PostgreSQL masing-masing.
- `ML_PACKAGE_ROOT` dengan lokasi folder ML di komputer masing-masing.

**Penting:** Jangan membagikan file `.env` yang berisi password atau informasi rahasia.

Lokasi `ML_PACKAGE_ROOT` harus menunjuk ke direktori yang di dalamnya terdapat folder package Python `restaurant_ml_analytics`.

---

## 7. Inisialisasi Database

**Catatan penting mengenai migration:**

Saat ini, migration Alembic yang tersedia baru mencakup pembuatan tabel `video_jobs`.

Enam tabel awal dibuat menggunakan SQLAlchemy `Base.metadata.create_all()`, sehingga belum memiliki baseline migration tersendiri.

Untuk database baru yang masih kosong, gunakan prosedur bootstrap sementara berikut.

Jalankan dari folder backend:

```bash
python -c "from app.database.connection import Base, engine; import app.models; Base.metadata.create_all(bind=engine); print('DATABASE TABLES CREATED')"
```

Kemudian jalankan:

```bash
alembic stamp head
```

Verifikasi:

```bash
alembic current
```

Revision yang diharapkan:

```text
d2d195a743ed
```

**Perhatian:** Prosedur bootstrap ini hanya untuk database baru yang kosong. Jangan menjalankannya pada database yang sudah memiliki data atau migration tanpa memeriksa kondisi database terlebih dahulu.

Baseline migration untuk seluruh tabel masih perlu dibuat sebagai pekerjaan lanjutan.

Untuk penerapan migration berikutnya:

```bash
alembic upgrade head
```

---

## 8. Integrasi Machine Learning

Integrasi ML sudah dilakukan menggunakan package ML asli.

Lokasi implementasi:

```text
app/services/ml_service.py
```

Backend menggunakan fungsi:

```python
from restaurant_ml_analytics.ml.predict import (
    load_model,
    predict_wait_time as ml_predict_wait_time,
)
```

Model digunakan untuk memprediksi waktu tunggu pelanggan berdasarkan beberapa fitur:

- `occupied_tables`
- `waiting_tables`
- `active_waiters`
- `total_customers`
- `customers_per_table`
- `hour`
- `day_type`

Hasil prediksi mencakup:

- `predicted_wait_time_minutes`
- `risk_level`
- `delay_threshold_minutes`
- `is_high_delay_risk`

Integrasi ML sudah berhasil diuji, termasuk proses pemuatan model, inferensi, penyimpanan hasil prediksi ke PostgreSQL, dan pengambilan kembali hasil prediksi melalui API.

**Penting:** Pertahankan package ML asli beserta format input dan output-nya. Koordinasikan terlebih dahulu jika ada kebutuhan perubahan.

---

## 9. Cara Menjalankan Backend

Pastikan environment Python aktif dan terminal berada di folder backend.

Jalankan:

```bash
uvicorn app.main:app --reload
```

Jika berhasil, backend dapat diakses melalui:

Alamat backend:

```text
http://127.0.0.1:8000
```

Dokumentasi API Swagger:

```text
http://127.0.0.1:8000/docs
```

Health check:

```text
http://127.0.0.1:8000/health
```

Pemeriksaan koneksi database:

```text
http://127.0.0.1:8000/health/database
```

---

## 10. Daftar API yang Tersedia

| Kelompok API | Fungsi |
|---|---|
| Restaurants | Mengelola data restoran |
| Tables | Mengelola data meja |
| Waiters | Mengelola data waiter |
| Customer Events | Mencatat dan memperbarui kejadian pelanggan |
| Occupancy Snapshots | Mencatat kondisi okupansi restoran |
| Predictions | Melakukan dan mengambil hasil prediksi ML |
| Analytics | Mengambil ringkasan analitik restoran |
| Video Jobs | Mengunggah video dan melihat riwayat pekerjaan |

Endpoint utama:

```text
POST   /restaurants/
GET    /restaurants/

POST   /tables/
GET    /tables/

POST   /waiters/
GET    /waiters/

POST   /customer-events/
GET    /customer-events/

POST   /occupancy-snapshots/
GET    /occupancy-snapshots/

POST   /predictions/events/{event_id}
GET    /predictions/events/{event_id}

GET    /analytics/restaurants/{restaurant_id}

POST   /video-jobs/upload
GET    /video-jobs/
GET    /video-jobs/{job_id}
```

Untuk melihat detail parameter, request body, dan response setiap endpoint, gunakan Swagger di `/docs`.

---

## 11. Video Upload API

Backend sudah menyediakan endpoint:

```text
POST /video-jobs/upload
```

Parameter yang dibutuhkan:

- `restaurant_id`
- `file`

Format file yang didukung:

- MP4
- AVI
- MOV
- MKV

Batas ukuran file: 500 MB.

Video disimpan pada:

```text
backend/storage/videos/
```

Setiap upload yang berhasil akan membuat record VideoJob pada database dengan status awal:

```text
pending
```

Saat ini, upload belum terhubung dengan pemrosesan CV otomatis.

---

## 12. Pekerjaan Integrasi CV dan Frontend

### A. Integrasi Computer Vision

Bagian CV dikerjakan oleh anggota tim yang bertanggung jawab atas Computer Vision.

Tahapan integrasi yang diperlukan:

1. Memeriksa struktur dan cara kerja package CV.
2. Menghubungkan video yang diunggah dengan sistem pemrosesan CV.
3. Menentukan format output hasil CV.
4. Mengirimkan hasil CV ke backend.
5. Menyimpan hasil pengolahan CV ke database.
6. Menghubungkan fitur hasil CV dengan service prediksi ML.
7. Memperbarui status VideoJob menjadi `processing`, `completed`, atau `failed` sesuai prosesnya.
8. Menambahkan penanganan error dan validasi data.

Format output CV perlu disepakati terlebih dahulu sebelum integrasi dilakukan.

### B. Integrasi Frontend

Bagian frontend dikerjakan oleh anggota tim yang bertanggung jawab atas tampilan dashboard.

Tahapan integrasi:

1. Menghubungkan frontend ke FastAPI backend.
2. Menggunakan endpoint REST API yang sudah tersedia.
3. Menampilkan informasi restoran dan meja.
4. Menampilkan jumlah pelanggan dan kondisi okupansi.
5. Menampilkan informasi waiter.
6. Menampilkan hasil prediksi waktu tunggu.
7. Menampilkan tingkat risiko keterlambatan.
8. Menampilkan data analitik restoran.
9. Mengimplementasikan fitur upload video dan status pemrosesannya.

Alamat backend saat pengembangan lokal:

```text
http://127.0.0.1:8000
```

Sesuaikan alamat API dengan lingkungan pengembangan frontend masing-masing.

---

## 13. Catatan Penting untuk Pengembangan

- Jangan mengubah atau menimpa package ML asli tanpa koordinasi.
- Pertahankan nama dan format fitur input ML.
- Jangan menganggap upload video otomatis menjalankan CV.
- Sepakati format output CV sebelum menghubungkannya ke backend.
- Koordinasikan setiap perubahan struktur database.
- Gunakan Swagger untuk memeriksa endpoint yang tersedia.
- Lakukan pengujian keseluruhan setelah integrasi CV dan frontend selesai.

---

## 14. Kesimpulan Status Proyek

Fondasi backend IRSM sudah dibuat dan diuji. Integrasi ML menggunakan package asli juga sudah berjalan.

Backend saat ini sudah dapat digunakan sebagai dasar pengerjaan integrasi CV dan frontend.

Pekerjaan berikutnya:

1. Mengintegrasikan Computer Vision dengan Video Upload API.
2. Menghubungkan hasil CV ke database dan service ML.
3. Mengintegrasikan frontend dengan backend.
4. Melakukan pengujian keseluruhan sistem.
5. Menyiapkan sistem untuk deployment.

**Status handoff: Backend dan integrasi ML tersedia. Integrasi CV dan Frontend masih menunggu pengerjaan.**
