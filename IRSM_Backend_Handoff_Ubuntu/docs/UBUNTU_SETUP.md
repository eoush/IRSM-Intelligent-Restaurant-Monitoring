# Setup awal di Ubuntu

Kamu sudah mengonfirmasi Ubuntu, VS Code, PostgreSQL, dan Git tersedia. Python tersedia tetapi versinya belum diperiksa.

Dari Terminal Ubuntu jalankan:
```bash
python3 --version
which python3
```
Kirim hasilnya sebelum memasang dependency. Target Python harus dipilih setelah versi aktif diketahui dan kompatibilitas scikit-learn 1.6.1 diuji.

Setup awal setelah versi disepakati:
```bash
mkdir -p ~/projects/intelligent-restaurant-monitoring/backend
cd ~/projects/intelligent-restaurant-monitoring/backend
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```
Buat `.env` dari `.env.example` setelah meninjau konfigurasi:
```bash
cp .env.example .env
```
Jalankan scaffold:
```bash
uvicorn app.main:app --reload
```
Buka `http://127.0.0.1:8000/docs` dan `http://127.0.0.1:8000/health`.

Catatan: langkah install requirements belum dilakukan dan belum diverifikasi di komputer pengguna. Jangan mengaktifkan `ML_LOAD_ON_STARTUP` sampai model asli tersedia di path package dan berhasil diuji.
