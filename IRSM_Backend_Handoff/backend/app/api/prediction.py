
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.models.customer_event import CustomerEvent
from app.models.prediction import Prediction
from app.services.ml_service import predict_wait_time
from app.schemas.prediction import PredictionResponse
from app.models.restaurant import Restaurant

router = APIRouter(
    prefix="/predictions",
    tags=["Predictions"],
)


@router.post(
    "/events/{event_id}",
    response_model=PredictionResponse,
    status_code=201,
)
def create_prediction(
    event_id: str,
    db: Session = Depends(get_db),
):
    event = db.query(CustomerEvent).filter(
        CustomerEvent.event_id == event_id
    ).first()

    if not event:
        raise HTTPException(
            status_code=404,
            detail="Customer event not found",
        )

    restaurant = db.query(Restaurant).filter(
        Restaurant.id == event.restaurant_id
    ).first()

    if not restaurant:
        raise HTTPException(
            status_code=404,
            detail="Restaurant not found",
        )

    try:
        local_timestamp = event.timestamp.astimezone(
            __import__("zoneinfo").ZoneInfo(restaurant.timezone)
        )

        day_type = (
            "Weekend"
            if local_timestamp.weekday() >= 5
            else "Weekday"
        )

        result = predict_wait_time(
            occupied_tables=event.occupied_tables,
            waiting_tables=event.waiting_tables,
            active_waiters=event.active_waiters,
            total_customers=event.total_customers,
            customers_per_table=event.customers_per_table,
            hour=local_timestamp.hour,
            day_type=day_type,
        )

    except Exception as exc:
        raise HTTPException(
            status_code=500,
            detail=f"Prediction failed: {str(exc)}",
        )

    prediction = Prediction(
        event_id=event.event_id,
        predicted_wait_time_minutes=result["predicted_wait_time_minutes"],
        risk_level=result["risk_level"],
        delay_threshold_minutes=result["delay_threshold_minutes"],
        is_high_delay_risk=result["is_high_delay_risk"],
        model_version=None,
    )

    db.add(prediction)
    db.commit()
    db.refresh(prediction)

    return prediction


@router.get(
    "/events/{event_id}",
    response_model=list[PredictionResponse],
)
def get_event_predictions(
    event_id: str,
    db: Session = Depends(get_db),
):
    event = db.query(CustomerEvent).filter(
        CustomerEvent.event_id == event_id
    ).first()

    if not event:
        raise HTTPException(
            status_code=404,
            detail="Customer event not found",
        )

    return (
        db.query(Prediction)
        .filter(Prediction.event_id == event_id)
        .order_by(Prediction.predicted_at.desc())
        .all()
    )
