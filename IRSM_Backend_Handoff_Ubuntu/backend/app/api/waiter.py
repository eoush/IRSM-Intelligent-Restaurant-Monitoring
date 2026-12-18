
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.models.waiter import Waiter
from app.models.restaurant import Restaurant
from app.schemas.waiter import (
    WaiterCreate,
    WaiterUpdate,
    WaiterResponse,
)

router = APIRouter(
    prefix="/waiters",
    tags=["Waiters"],
)


@router.post("/", response_model=WaiterResponse, status_code=201)
def create_waiter(
    waiter: WaiterCreate,
    db: Session = Depends(get_db),
):
    restaurant = db.query(Restaurant).filter(
        Restaurant.id == waiter.restaurant_id
    ).first()

    if not restaurant:
        raise HTTPException(
            status_code=404,
            detail="Restaurant not found",
        )

    new_waiter = Waiter(**waiter.model_dump())

    db.add(new_waiter)

    try:
        db.commit()
        db.refresh(new_waiter)
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Waiter code already exists in this restaurant",
        )

    return new_waiter


@router.get("/", response_model=list[WaiterResponse])
def get_waiters(
    restaurant_id: UUID | None = None,
    is_active: bool | None = None,
    db: Session = Depends(get_db),
):
    query = db.query(Waiter)

    if restaurant_id:
        query = query.filter(Waiter.restaurant_id == restaurant_id)

    if is_active is not None:
        query = query.filter(Waiter.is_active == is_active)

    return query.order_by(Waiter.waiter_code.asc()).all()


@router.get("/{waiter_id}", response_model=WaiterResponse)
def get_waiter(
    waiter_id: UUID,
    db: Session = Depends(get_db),
):
    waiter = db.query(Waiter).filter(
        Waiter.id == waiter_id
    ).first()

    if not waiter:
        raise HTTPException(
            status_code=404,
            detail="Waiter not found",
        )

    return waiter


@router.patch("/{waiter_id}", response_model=WaiterResponse)
def update_waiter(
    waiter_id: UUID,
    waiter_update: WaiterUpdate,
    db: Session = Depends(get_db),
):
    waiter = db.query(Waiter).filter(
        Waiter.id == waiter_id
    ).first()

    if not waiter:
        raise HTTPException(
            status_code=404,
            detail="Waiter not found",
        )

    update_data = waiter_update.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(waiter, key, value)

    try:
        db.commit()
        db.refresh(waiter)
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Waiter code already exists in this restaurant",
        )

    return waiter


@router.delete("/{waiter_id}")
def delete_waiter(
    waiter_id: UUID,
    db: Session = Depends(get_db),
):
    waiter = db.query(Waiter).filter(
        Waiter.id == waiter_id
    ).first()

    if not waiter:
        raise HTTPException(
            status_code=404,
            detail="Waiter not found",
        )

    db.delete(waiter)
    db.commit()

    return {
        "success": True,
        "message": "Waiter deleted successfully",
    }
