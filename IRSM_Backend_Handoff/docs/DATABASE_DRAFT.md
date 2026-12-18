# Database Draft

Tabel kandidat:
- `restaurants`: identitas restoran dan timezone.
- `tables`: kode meja, restaurant_id, kapasitas, roi_config JSONB, aktif.
- `waiters`: data waiter dan status aktif.
- `customer_events`: event satu kelompok pada satu meja, timestamp, lifecycle, snapshot operasional, actual_wait_time.
- `predictions`: hasil prediksi dan snapshot tujuh fitur.
- `video_jobs`: metadata file video dan status pemrosesan.
- `occupancy_snapshots`: opsional jika dibutuhkan metrik occupancy berbobot waktu.

Relasi:
- restaurants 1—N tables
- restaurants 1—N waiters
- tables 1—N customer_events
- customer_events 1—N predictions
- restaurants 1—N video_jobs
- video_jobs 1—N customer_events (opsional melalui video_job_id)

Aturan:
- `event_id` unik/idempotent.
- timestamp disimpan sebagai `TIMESTAMPTZ`.
- `service_started_at` nullable.
- `actual_wait_time` nullable; dihitung Backend hanya jika service_started_at tersedia.
- `waiting_tables <= occupied_tables`.
- jangan menyimpan agregasi KPI jika dapat dihitung dari event historis.
- occupancy snapshots opsional, bukan wajib MVP.
- Skema final masih TBD dan perlu persetujuan sebelum migration produksi.
