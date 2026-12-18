# Integrasi ML & Analytics — kontrak berdasarkan source

Arsip source asli tersedia di `reference/restaurant_ml_analytics_package_original.zip`.
Arsip ini tidak diubah. Ekstrak ke folder kerja dan letakkan package `restaurant_ml_analytics/` di Python import path Backend.

## Machine Learning

Source:
- `restaurant_ml_analytics/config.py`
- `restaurant_ml_analytics/ml/predict.py`

Fungsi:
- `load_model(model_path=MODEL_PATH)`
- `predict_wait_time(occupied_tables, waiting_tables, active_waiters, total_customers, customers_per_table, hour, day_type, model=None)`

Urutan `FEATURE_COLUMNS`:
1. `occupied_tables`
2. `waiting_tables`
3. `active_waiters`
4. `total_customers`
5. `customers_per_table`
6. `hour`
7. `day_type`

`load_model()` menggunakan `joblib.load()`. Source menyimpan model pada path relatif package:
`models/restaurant_wait_time_model.pkl`.

Prediksi menggunakan DataFrame satu baris dengan kolom sesuai urutan `FEATURE_COLUMNS`. Hasil berupa dictionary:
- `predicted_wait_time_minutes`
- `risk_level`
- `delay_threshold_minutes`
- `is_high_delay_risk`

Risk band pada source: Low ≤ 5; Medium > 5 sampai threshold 10; High > 10. Threshold dan risk band adalah asumsi prototipe.

Jangan gunakan `actual_wait_time`, `seated_at`, atau `service_started_at` sebagai input model. Model dimuat satu kali saat startup, bukan setiap request.

## Asal tujuh fitur
| Fitur | Sumber |
|---|---|
| occupied_tables | snapshot CV/Backend |
| waiting_tables | snapshot CV/Backend |
| active_waiters | data operasional waiter dari Backend |
| total_customers | snapshot CV/Backend |
| customers_per_table | CV |
| hour | timestamp lokal restoran |
| day_type | tanggal lokal: Weekday/Weekend |

## Analytics

Source:
`restaurant_ml_analytics/analytics/performance.py`

Signature:
`generate_analytics(data, delay_threshold=DELAY_THRESHOLD_MINUTES, total_table_capacity=TOTAL_TABLE_CAPACITY)`

Kolom wajib:
`date`, `timestamp`, `occupied_tables`, `waiting_tables`, `active_waiters`, `total_customers`, `customers_per_table`, `actual_wait_time`.

Output:
- `kpis`: dictionary
- `daily`, `weekly`, `monthly`, `hourly`: Pandas DataFrame

Source menolak nilai missing pada kolom numerik, termasuk `actual_wait_time`. Namun kontrak proyek mewajibkan event belum dilayani menyimpan `actual_wait_time = null`, bukan 0. Karena itu Backend perlu memisahkan event yang sudah dilayani untuk pemanggilan fungsi Analytics, sementara jumlah event/arrival perlu dihitung dari populasi seluruh event sesuai definisi KPI. Jangan ubah source atau rumus KPI tanpa persetujuan tim Analytics.

## Dependency source asli
- pandas >= 2.0
- numpy >= 1.24
- scikit-learn >= 1.3
- xgboost >= 2.0
- joblib >= 1.3

Spesifikasi proyek meminta baseline scikit-learn 1.6.1 untuk uji kompatibilitas model. Buat environment bersih dan uji `joblib.load()` pada versi yang disepakati sebelum integrasi dinyatakan berhasil.
