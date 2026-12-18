# Intelligent Restaurant Service Monitoring — Backend Handoff

**Status:** paket handoff dokumentasi + scaffold awal, bukan Backend production.
**Target development:** Ubuntu Linux.
**Source ML/Analytics:** arsip asli disertakan tanpa modifikasi.

## Cara memakai paket ini
1. Baca `docs/PROJECT_STATUS.md`.
2. Baca `docs/ML_ANALYTICS_INTEGRATION.md`.
3. Baca `docs/API_CONTRACT.md` dan `docs/CV_FRONTEND_CONTRACT.md`.
4. Gunakan `backend/requirements.txt` sebagai daftar dependency awal yang perlu diuji.
5. Jangan menjalankan SQL draft pada database berisi data penting sebelum direview.
6. Ikuti langkah setup Ubuntu pada `docs/UBUNTU_SETUP.md`.

## Isi paket
- `backend/`: scaffold FastAPI minimal.
- `database/`: rancangan SQL awal.
- `docs/`: arsitektur, kontrak, integrasi, testing, TBD, dan setup Ubuntu.
- `reference/restaurant_ml_analytics_package_original.zip`: arsip ML/Analytics asli, tidak dimodifikasi.

## Batasan penting
- Belum ada koneksi SQLAlchemy/PostgreSQL dalam scaffold ini.
- Belum ada CRUD API publik yang terimplementasi.
- Belum ada worker pemrosesan video.
- Model `.pkl` dan CSV tidak digabungkan ke arsip ini; keduanya tetap merupakan artefak proyek yang sudah kamu unggah sebelumnya. README source ML menyatakan model perlu diletakkan di folder `models/`.
- Tidak ada klaim bahwa model sudah berhasil dimuat di Ubuntu atau seluruh Backend sudah diuji.

SHA-256 arsip ML/Analytics asli yang disertakan:
`3765b03973837959ba9dd059f6697264b9122997f740ba6a9d63785f47e59d27`
