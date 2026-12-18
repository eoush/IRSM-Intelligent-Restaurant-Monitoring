
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.models.occupancy_snapshot import OccupancySnapshot
from app.models.restaurant import Restaurant
from app.schemas.occupancy_snapshot import (
    OccupancySnapshotCreate,
    OccupancySnapshotResponse,
)

router = APIRouter(
    prefix="/occupancy-snapshots",
    tags=["Occupancy Snapshots"],
)


@router.post("/", response_model=OccupancySnapshotResponse, status_code=201)
def create_occupancy_snapshot(
    snapshot: OccupancySnapshotCreate,
    db: Session = Depends(get_db),
):
    restaurant = db.query(Restaurant).filter(
        Restaurant.id == snapshot.restaurant_id
    ).first()

    if not restaurant:
        raise HTTPException(
            status_code=404,
            detail="Restaurant not found",
        )

    new_snapshot = OccupancySnapshot(**snapshot.model_dump())

    db.add(new_snapshot)
    db.commit()
    db.refresh(new_snapshot)

    return new_snapshot


@router.get("/", response_model=list[OccupancySnapshotResponse])
def get_occupancy_snapshots(
    restaurant_id: UUID | None = None,
    db: Session = Depends(get_db),
):
    query = db.query(OccupancySnapshot)

    if restaurant_id:
        query = query.filter(
            OccupancySnapshot.restaurant_id == restaurant_id
        )

    return query.order_by(
        OccupancySnapshot.recorded_at.desc()
    ).all()


@router.get("/{snapshot_id}", response_model=OccupancySnapshotResponse)
def get_occupancy_snapshot(
    snapshot_id: UUID,
    db: Session = Depends(get_db),
):
    snapshot = db.query(OccupancySnapshot).filter(
        OccupancySnapshot.id == snapshot_id
    ).first()

    if not snapshot:
        raise HTTPException(
            status_code=404,
            detail="Occupancy snapshot not found",
        )

    return snapshot


@router.delete("/{snapshot_id}")
def delete_occupancy_snapshot(
    snapshot_id: UUID,
    db: Session = Depends(get_db),
):
    snapshot = db.query(OccupancySnapshot).filter(
        OccupancySnapshot.id == snapshot_id
    ).first()

    if not snapshot:
        raise HTTPException(
            status_code=404,
            detail="Occupancy snapshot not found",
        )

    db.delete(snapshot)
    db.commit()

    return {
        "success": True,
        "message": "Occupancy snapshot deleted successfully",
    }
