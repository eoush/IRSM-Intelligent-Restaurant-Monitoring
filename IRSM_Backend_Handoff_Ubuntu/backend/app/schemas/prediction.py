
from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict


class PredictionResponse(BaseModel):
    id: UUID
    event_id: str
    predicted_wait_time_minutes: float
    risk_level: str
    delay_threshold_minutes: float
    is_high_delay_risk: bool
    model_version: str | None
    predicted_at: datetime

    model_config = ConfigDict(from_attributes=True)
