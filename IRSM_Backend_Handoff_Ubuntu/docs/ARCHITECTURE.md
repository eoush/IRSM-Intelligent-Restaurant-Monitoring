# Arsitektur Backend

```text
Pengguna
   |
   v
React Frontend -- REST/HTTP --> FastAPI Backend
                                  |
             +--------------------+------------------+
             |                    |                  |
             v                    v                  v
        PostgreSQL          ML package          Analytics package
             ^              XGBoost             Pandas / NumPy
             |                    ^                  ^
             |                    |                  |
             +---------------- Backend mengambil data historis
                                  ^
                                  |
                         Computer Vision
                       YOLO / OpenCV / ByteTrack
                                  ^
                                  |
                           Video Job Worker
```

## Arah komunikasi
1. Frontend mengunggah video ke Backend.
2. Backend menyimpan file/job dan mengembalikan `job_id` tanpa menunggu proses video.
3. Worker/CV membaca video dan mengirim event ke endpoint Backend.
4. Backend memvalidasi event, menghitung actual wait time, dan menyimpan ke PostgreSQL.
5. Backend membangun tujuh fitur dan memanggil fungsi ML.
6. Backend mengambil data historis PostgreSQL dan memanggil Analytics.
7. Frontend hanya membaca REST API Backend.

CV dan ML/Analytics tidak mengakses database utama secara langsung.
