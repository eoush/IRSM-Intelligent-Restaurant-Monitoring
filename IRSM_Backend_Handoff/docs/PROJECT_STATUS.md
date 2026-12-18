# Status Pekerjaan Backend

## Yang sudah dianalisis / dirancang
- Arsitektur: React Frontend ↔ FastAPI ↔ PostgreSQL, dengan CV, ML, Analytics melalui Backend.
- Teknologi: FastAPI, PostgreSQL, SQLAlchemy, Pydantic, REST API.
- Data contract event dan tujuh fitur ML.
- Endpoint publik yang dibutuhkan.
- Database awal: restaurants, tables, waiters, customer_events, predictions, video_jobs; occupancy_snapshots opsional.
- Batasan Analytics ketika `actual_wait_time` null.
- Rencana upload video asynchronous/background worker.
- Keputusan TBD dari spesifikasi.

## Yang sudah diperiksa dari source package ML/Analytics
- `restaurant_ml_analytics/config.py`
- `restaurant_ml_analytics/ml/predict.py`
- `restaurant_ml_analytics/analytics/performance.py`
- `restaurant_ml_analytics/requirements.txt`
- `restaurant_ml_analytics/README.md`

## Yang belum diimplementasikan / belum dibuktikan
- Backend FastAPI lengkap.
- SQLAlchemy models, session, repository, dan koneksi PostgreSQL.
- Migration Alembic yang executable.
- Endpoint customer events, predictions, analytics, tables, video jobs.
- Worker CV/video.
- Auth, CORS final, deployment.
- Runtime load model di environment Ubuntu pengguna.
- End-to-end test dengan CV dan Frontend.

## Checklist 11 item
| No | Item | Status saat handoff |
|---:|---|---|
| 1 | Folder source code Backend / ZIP | Scaffold minimal saja; belum aplikasi lengkap |
| 2 | Database schema / migration | SQL draft; belum migration final |
| 3 | requirements.txt | Draft dependency |
| 4 | .env.example | Tersedia sebagai template |
| 5 | README.md | Tersedia |
| 6 | API documentation | Draft kontrak |
| 7 | Dokumen integrasi CV | Draft kontrak |
| 8 | Dokumen integrasi Frontend | Draft kontrak |
| 9 | Dokumentasi ML & Analytics | Berdasarkan source yang diperiksa |
| 10 | Hasil testing | Test source ML/Analytics yang tercatat di spesifikasi; Backend belum diuji |
| 11 | Daftar TBD dan mock features | Tersedia |

Jangan mengubah status menjadi selesai sebelum test nyata dilakukan.
