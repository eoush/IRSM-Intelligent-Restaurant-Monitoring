
import os
import uuid
from pathlib import Path

from fastapi import UploadFile, HTTPException


BASE_DIR = Path(__file__).resolve().parents[2]
VIDEO_STORAGE_DIR = BASE_DIR / "storage" / "videos"

ALLOWED_EXTENSIONS = {".mp4", ".avi", ".mov", ".mkv"}
MAX_FILE_SIZE = 500 * 1024 * 1024  # 500 MB


async def save_video(file: UploadFile):
    extension = Path(file.filename or "").suffix.lower()

    if extension not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail="Format video tidak didukung."
        )

    VIDEO_STORAGE_DIR.mkdir(parents=True, exist_ok=True)

    stored_filename = f"{uuid.uuid4()}{extension}"
    file_path = VIDEO_STORAGE_DIR / stored_filename

    total_size = 0

    try:
        with file_path.open("wb") as destination:
            while chunk := await file.read(1024 * 1024):
                total_size += len(chunk)

                if total_size > MAX_FILE_SIZE:
                    raise HTTPException(
                        status_code=413,
                        detail="Ukuran video melebihi batas 500 MB."
                    )

                destination.write(chunk)

    except Exception:
        file_path.unlink(missing_ok=True)
        raise

    finally:
        await file.close()

    return {
        "original_filename": file.filename,
        "stored_filename": stored_filename,
        "file_path": str(file_path),
        "file_size": total_size,
    }
