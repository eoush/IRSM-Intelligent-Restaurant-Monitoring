# Testing: rencana dan status

## Sudah ada bukti sebelumnya
Spesifikasi proyek mencatat pengujian ML/Analytics prototipe selesai. Dataset sintetis memiliki 1.500 baris dan 12 kolom. Angka Analytics acuan:
- total customer events: 1.500
- total customers across recorded events: 5.241
- average waiting time: 6,11 menit
- delayed events: 229
- delayed service rate: 15,27%
- average table occupancy: 54,51%
- peak arrival hour: 12
- peak hour arrival events: 250

Angka ini berasal dari dataset sintetis, bukan validasi operasi restoran nyata.

## Belum diuji pada Backend baru
- FastAPI start di Ubuntu.
- PostgreSQL connection dari SQLAlchemy.
- pembuatan tabel/migration.
- create/read customer event.
- idempotency event_id.
- actual_wait_time null dan perhitungan.
- model pickle load pada environment target.
- prediction persist.
- Analytics filter tanggal dan JSON serialization.
- video job/worker.
- integrasi Frontend/CV.

## Test plan
1. `GET /health` mengembalikan status.
2. Tes PostgreSQL dengan koneksi SQLAlchemy.
3. Migration pada database kosong.
4. POST event valid dan cek row tersimpan.
5. POST event_id duplikat dengan payload sama dan berbeda.
6. Pastikan waiting event menyimpan service_started_at/actual_wait_time null.
7. PATCH service_started_at dan cek selisih menit.
8. Load model asli dengan dependency yang dikunci.
9. Panggil predict_wait_time dan cek nama output.
10. Panggil generate_analytics pada completed events.
11. Pastikan waiting events tidak menjadi nilai nol pada average wait.
12. Pastikan filter start_date/end_date dan serialisasi DataFrame.
13. Upload video, dapatkan job_id, cek lifecycle.
14. Test response error 404/409/422/500.
