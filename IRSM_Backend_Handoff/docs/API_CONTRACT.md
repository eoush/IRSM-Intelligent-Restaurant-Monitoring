# Draft REST API Contract

Base prefix: `/api/v1`. Semua timestamp ISO-8601 dengan timezone.

## Events
- `POST /events` — CV mengirim event customer-party.
- `GET /events` — Frontend mengambil daftar event; filter `start_date`, `end_date`, `table_id`, `status`, `limit`, `offset`.
- `GET /events/{event_id}` — detail event.
- `PATCH /events/{event_id}` — update `service_started_at` atau waktu departure (field departure masih TBD).

Contoh request CV:
```json
{
  "event_id": "EVT-0001",
  "table_id": "T01",
  "timestamp": "2026-12-16T18:00:00+07:00",
  "seated_at": "2026-12-16T18:00:00+07:00",
  "service_started_at": null,
  "customers_per_table": 4,
  "occupied_tables": 5,
  "waiting_tables": 2,
  "total_customers": 14
}
```
Backend menambahkan `active_waiters` dari data operasional, menghitung `actual_wait_time`, dan mengelola status.

## Predictions
- `POST /predictions/wait-time` — request publik disarankan hanya `{"event_id":"EVT-0001"}`; Backend mengambil fitur sendiri.
- `GET /predictions/{event_id}` — prediksi terbaru.

Tujuh fitur model tidak boleh diubah urutan atau namanya.

## Analytics
- `GET /analytics/overview`
- `GET /analytics/daily`
- `GET /analytics/weekly`
- `GET /analytics/monthly`
- `GET /analytics/hourly`

Semua endpoint mendukung `start_date` dan `end_date` dengan format `YYYY-MM-DD`, ditafsirkan dalam timezone restoran.

## Tables
- `GET /tables`
- `GET /tables/{table_id}`

## Video jobs
- `POST /video-jobs` — `multipart/form-data` dengan field `file`, mengembalikan `202 Accepted` dan `job_id`.
- `GET /video-jobs/{job_id}` — status `queued`, `processing`, `completed`, atau `failed`.

## Format response
Sukses:
```json
{"success":true,"message":"OK","data":{},"meta":{}}
```
Error:
```json
{"success":false,"error":{"code":"VALIDATION_ERROR","message":"Invalid request","details":{}}}
```

Kontrak ini draft, bukan klaim endpoint sudah tersedia.
