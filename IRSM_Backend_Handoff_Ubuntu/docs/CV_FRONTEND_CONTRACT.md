# Kontrak lintas tim: Computer Vision dan Frontend

## Computer Vision → Backend
CV bertanggung jawab membaca video, deteksi YOLO, tracking ByteTrack, menghubungkan objek ke ROI meja, dan mengidentifikasi waktu duduk serta interaksi pelayanan pertama.

CV tidak mengakses PostgreSQL, tidak menghitung actual_wait_time, tidak memanggil model prediksi, dan tidak menghitung KPI historis.

Satu event mewakili satu kelompok pelanggan di satu meja. `event_id` harus stabil untuk retry. Event belum dilayani harus mengirim `service_started_at: null`. Ketika pelayanan pertama terjadi, CV mengirim update ke event; Backend menghitung selisih timestamp.

`active_waiters` dikelola Backend dari data operasional, bukan jumlah orang yang terlihat kamera.

## Backend → Frontend
Frontend hanya memakai REST API Backend; tidak mengakses database atau ML package secara langsung.

Dashboard membutuhkan:
- status meja;
- total pelanggan, meja terisi, meja menunggu;
- waiter aktif;
- prediksi waktu tunggu dan risiko;
- average waiting time;
- delayed service rate;
- table occupancy;
- daily, weekly, monthly, hourly analytics.

Prediksi High tidak sama dengan keterlambatan aktual. Waiting event tidak masuk denominator average actual waiting time atau delayed service rate.
