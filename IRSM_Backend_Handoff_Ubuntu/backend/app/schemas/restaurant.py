from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class RestaurantCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=150)
    timezone: str = Field(default="Asia/Jakarta", max_length=64)


class RestaurantUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=1, max_length=150)
    timezone: str | None = Field(default=None, max_length=64)


class RestaurantResponse(BaseModel):
    id: UUID
    name: str
    timezone: str
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
