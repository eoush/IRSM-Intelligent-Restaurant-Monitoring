# TBD dan Mock

- ID restoran dan dukungan multi-restoran.
- Sumber final occupied_tables, waiting_tables, total_customers (CV/Backend snapshot).
- Event ID producer dan kebijakan idempotency.
- Timestamp timezone per restoran.
- Deteksi service_started_at yang andal dari CV.
- Field departure dan definisi completed.
- Active waiter roster: siapa yang mengubah status dan kapan.
- Confidence field untuk hasil CV yang tidak meyakinkan.
- Video worker: Celery/Redis atau proses terpisah.
- Lokasi penyimpanan video dan batas ukuran/format.
- Konvensi minggu (Senin–Minggu).
- Auth service CV dan auth pengguna Frontend.
- CORS origin final.
- Deployment, domain, HTTPS, logging/monitoring.
- Final database schema dan API contract perlu persetujuan tim.

Mock:
- Saat ini hanya endpoint health scaffold.
- Tidak ada CV mock yang menghasilkan event.
- Tidak ada video worker.
- Tidak ada hasil prediksi dummy yang disajikan sebagai prediksi model.
