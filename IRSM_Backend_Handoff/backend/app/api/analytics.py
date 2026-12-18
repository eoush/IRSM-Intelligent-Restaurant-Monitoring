
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import func
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.models.restaurant import Restaurant
from app.models.table import Table
from app.models.waiter import Waiter
from app.models.customer_event import CustomerEvent
from app.models.occupancy_snapshot import OccupancySnapshot
from app.models.prediction import Prediction
from app.schemas.analytics import RestaurantAnalyticsResponse

router = APIRouter(
    prefix="/analytics",
    tags=["Analytics"],
)


@router.get(
    "/restaurants/{restaurant_id}",
    response_model=RestaurantAnalyticsResponse,
)
def get_restaurant_analytics(
    restaurant_id: UUID,
    db: Session = Depends(get_db),
):
    restaurant = db.query(Restaurant).filter(
        Restaurant.id == restaurant_id
    ).first()

    if not restaurant:
        raise HTTPException(
            status_code=404,
            detail="Restaurant not found",
        )

    total_tables = db.query(Table).filter(
        Table.restaurant_id == restaurant_id,
        Table.is_active == True,
    ).count()

    total_waiters = db.query(Waiter).filter(
        Waiter.restaurant_id == restaurant_id
    ).count()

    active_waiters = db.query(Waiter).filter(
        Waiter.restaurant_id == restaurant_id,
        Waiter.is_active == True,
    ).count()

    latest_snapshot = (
        db.query(OccupancySnapshot)
        .filter(OccupancySnapshot.restaurant_id == restaurant_id)
        .order_by(OccupancySnapshot.recorded_at.desc())
        .first()
    )

    occupied_tables = (
        latest_snapshot.occupied_tables if latest_snapshot else 0
    )

    waiting_tables = (
        latest_snapshot.waiting_tables if latest_snapshot else 0
    )

    total_customers = (
        latest_snapshot.total_customers if latest_snapshot else 0
    )

    prediction_query = (
        db.query(Prediction)
        .join(
            CustomerEvent,
            Prediction.event_id == CustomerEvent.event_id,
        )
        .filter(CustomerEvent.restaurant_id == restaurant_id)
    )

    total_predictions = prediction_query.count()

    average_wait = prediction_query.with_entities(
        func.avg(Prediction.predicted_wait_time_minutes)
    ).scalar()

    low_risk_count = prediction_query.filter(
        func.lower(Prediction.risk_level) == "low"
    ).count()

    medium_risk_count = prediction_query.filter(
        func.lower(Prediction.risk_level) == "medium"
    ).count()

    high_risk_count = prediction_query.filter(
        func.lower(Prediction.risk_level) == "high"
    ).count()

    return RestaurantAnalyticsResponse(
        restaurant_id=restaurant.id,
        restaurant_name=restaurant.name,
        total_tables=total_tables,
        occupied_tables=occupied_tables,
        waiting_tables=waiting_tables,
        total_waiters=total_waiters,
        active_waiters=active_waiters,
        total_customers=total_customers,
        total_predictions=total_predictions,
        average_predicted_wait_time=(
            round(float(average_wait), 2)
            if average_wait is not None
            else None
        ),
        low_risk_count=low_risk_count,
        medium_risk_count=medium_risk_count,
        high_risk_count=high_risk_count,
    )
