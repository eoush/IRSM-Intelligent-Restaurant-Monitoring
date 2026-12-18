
from uuid import UUID

from fastapi import (
    APIRouter,
    Depends,
    HTTPException,
    UploadFile,
    File,
)
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.models.video_job import VideoJob
from app.models.restaurant import Restaurant
from app.schemas.video_job import VideoJobResponse
from app.services.video_service import save_video


router = APIRouter(
    prefix="/video-jobs",
    tags=["Video Jobs"]
)


@router.post("/upload", response_model=VideoJobResponse, status_code=201)
async def upload_video(
    restaurant_id: UUID,
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
):
    restaurant = db.query(Restaurant).filter(
        Restaurant.id == restaurant_id
    ).first()

    if not restaurant:
        raise HTTPException(
            status_code=404,
            detail="Restaurant tidak ditemukan."
        )

    saved_file = await save_video(file)

    video_job = VideoJob(
        restaurant_id=restaurant_id,
        original_filename=saved_file["original_filename"],
        stored_filename=saved_file["stored_filename"],
        file_path=saved_file["file_path"],
        status="pending",
    )

    try:
        db.add(video_job)
        db.commit()
        db.refresh(video_job)
    except Exception:
        db.rollback()

        from pathlib import Path
        Path(saved_file["file_path"]).unlink(missing_ok=True)

        raise HTTPException(
            status_code=500,
            detail="Gagal menyimpan video job ke database."
        )

    return video_job


@router.get("/", response_model=list[VideoJobResponse])
def get_video_jobs(
    restaurant_id: UUID | None = None,
    db: Session = Depends(get_db),
):
    query = db.query(VideoJob)

    if restaurant_id:
        query = query.filter(
            VideoJob.restaurant_id == restaurant_id
        )

    return query.order_by(VideoJob.created_at.desc()).all()


@router.get("/{job_id}", response_model=VideoJobResponse)
def get_video_job(
    job_id: UUID,
    db: Session = Depends(get_db),
):
    job = db.query(VideoJob).filter(
        VideoJob.id == job_id
    ).first()

    if not job:
        raise HTTPException(
            status_code=404,
            detail="Video job tidak ditemukan."
        )

    return job
