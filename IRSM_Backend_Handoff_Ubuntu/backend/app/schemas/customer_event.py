from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class CustomerEventCreate(BaseModel):
    event_id: str = Field(..., min_length=1, max_length=100)
    restaurant_id: UUID
    table_id: UUID
    timestamp: datetime
    seated_at: datetime
    customers_per_table: int = Field(..., gt=0)
    occupied_tables: int = Field(..., ge=0)
    waiting_tables: int = Field(..., ge=0)
    total_customers: int = Field(..., ge=0)
    status: str = Field(default="waiting", max_length=30)


class CustomerEventUpdate(BaseModel):
    service_started_at: datetime | None = None
    actual_wait_time_minutes: float | None = Field(default=None, ge=0)
    status: str | None = Field(default=None, max_length=30)


class CustomerEventResponse(BaseModel):
    id: UUID
    event_id: str
    restaurant_id: UUID
    table_id: UUID
    timestamp: datetime
    seated_at: datetime
    service_started_at: datetime | None
    customers_per_table: int
    occupied_tables: int
    waiting_tables: int
    active_waiters: int
    total_customers: int
    actual_wait_time_minutes: float | None
    status: str
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
