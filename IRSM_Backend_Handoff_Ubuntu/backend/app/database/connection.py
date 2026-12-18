import os

from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

# Membaca konfigurasi dari file .env
load_dotenv()

# Mengambil alamat database
DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
    raise ValueError("DATABASE_URL belum ditemukan di file .env")

# Membuat koneksi database
engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True
)

# Membuat pengelola session database
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

# Base untuk model database
Base = declarative_base()


# Fungsi untuk menyediakan koneksi database
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
