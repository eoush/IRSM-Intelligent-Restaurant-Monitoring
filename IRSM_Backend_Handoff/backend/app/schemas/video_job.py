
from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict


class VideoJobResponse(BaseModel):
    id: UUID
    restaurant_id: UUID
    original_filename: str
    stored_filename: str
    status: str
    error_message: str | None = None
    started_at: datetime | None = None
    completed_at: datetime | None = None
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
