
from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class WaiterCreate(BaseModel):
    restaurant_id: UUID
    waiter_code: str = Field(..., min_length=1, max_length=30)
    display_name: str = Field(..., min_length=1, max_length=100)
    is_active: bool = False


class WaiterUpdate(BaseModel):
    waiter_code: str | None = Field(default=None, min_length=1, max_length=30)
    display_name: str | None = Field(default=None, min_length=1, max_length=100)
    is_active: bool | None = None


class WaiterResponse(BaseModel):
    id: UUID
    restaurant_id: UUID
    waiter_code: str
    display_name: str
    is_active: bool
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
