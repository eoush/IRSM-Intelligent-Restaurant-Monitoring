
from uuid import UUID

from pydantic import BaseModel


class RestaurantAnalyticsResponse(BaseModel):
    restaurant_id: UUID
    restaurant_name: str

    total_tables: int
    occupied_tables: int
    waiting_tables: int

    total_waiters: int
    active_waiters: int

    total_customers: int

    total_predictions: int
    average_predicted_wait_time: float | None

    low_risk_count: int
    medium_risk_count: int
    high_risk_count: int
