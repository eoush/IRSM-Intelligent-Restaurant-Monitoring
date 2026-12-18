
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.models.customer_event import CustomerEvent
from app.models.restaurant import Restaurant
from app.models.table import Table
from app.models.waiter import Waiter
from app.schemas.customer_event import (
    CustomerEventCreate,
    CustomerEventUpdate,
    CustomerEventResponse,
)

router = APIRouter(
    prefix="/customer-events",
    tags=["Customer Events"],
)


@router.post("/", response_model=CustomerEventResponse, status_code=201)
def create_customer_event(
    event: CustomerEventCreate,
    db: Session = Depends(get_db),
):
    restaurant = db.query(Restaurant).filter(
        Restaurant.id == event.restaurant_id
    ).first()

    if not restaurant:
        raise HTTPException(status_code=404, detail="Restaurant not found")

    table = db.query(Table).filter(
        Table.id == event.table_id,
        Table.restaurant_id == event.restaurant_id,
        Table.is_active == True,
    ).first()

    if not table:
        raise HTTPException(
            status_code=404,
            detail="Active table not found in this restaurant",
        )

    if event.customers_per_table > table.capacity:
        raise HTTPException(
            status_code=400,
            detail="Number of customers exceeds table capacity",
        )

    existing_event = db.query(CustomerEvent).filter(
        CustomerEvent.event_id == event.event_id
    ).first()

    if existing_event:
        raise HTTPException(status_code=409, detail="Event ID already exists")

    active_waiters = db.query(Waiter).filter(
        Waiter.restaurant_id == event.restaurant_id,
        Waiter.is_active == True,
    ).count()

    new_event = CustomerEvent(
        **event.model_dump(),
        active_waiters=active_waiters,
    )

    db.add(new_event)
    db.commit()
    db.refresh(new_event)

    return new_event


@router.get("/", response_model=list[CustomerEventResponse])
def get_customer_events(
    restaurant_id: UUID | None = None,
    db: Session = Depends(get_db),
):
    query = db.query(CustomerEvent)

    if restaurant_id:
        query = query.filter(
            CustomerEvent.restaurant_id == restaurant_id
        )

    return query.order_by(CustomerEvent.timestamp.desc()).all()


@router.get("/{event_id}", response_model=CustomerEventResponse)
def get_customer_event(
    event_id: str,
    db: Session = Depends(get_db),
):
    event = db.query(CustomerEvent).filter(
        CustomerEvent.event_id == event_id
    ).first()

    if not event:
        raise HTTPException(status_code=404, detail="Customer event not found")

    return event


@router.patch("/{event_id}", response_model=CustomerEventResponse)
def update_customer_event(
    event_id: str,
    event_update: CustomerEventUpdate,
    db: Session = Depends(get_db),
):
    event = db.query(CustomerEvent).filter(
        CustomerEvent.event_id == event_id
    ).first()

    if not event:
        raise HTTPException(status_code=404, detail="Customer event not found")

    update_data = event_update.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(event, key, value)

    db.commit()
    db.refresh(event)

    return event
