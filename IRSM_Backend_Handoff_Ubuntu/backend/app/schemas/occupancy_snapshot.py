
from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class OccupancySnapshotCreate(BaseModel):
    restaurant_id: UUID
    occupied_tables: int = Field(..., ge=0)
    waiting_tables: int = Field(..., ge=0)
    total_customers: int = Field(..., ge=0)
    recorded_at: datetime


class OccupancySnapshotResponse(BaseModel):
    id: UUID
    restaurant_id: UUID
    occupied_tables: int
    waiting_tables: int
    total_customers: int
    recorded_at: datetime
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
