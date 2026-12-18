from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class TableCreate(BaseModel):
    restaurant_id: UUID
    table_number: str = Field(..., min_length=1, max_length=20)
    capacity: int = Field(..., gt=0)
    is_active: bool = True


class TableUpdate(BaseModel):
    table_number: str | None = Field(default=None, min_length=1, max_length=20)
    capacity: int | None = Field(default=None, gt=0)
    is_active: bool | None = None


class TableResponse(BaseModel):
    id: UUID
    restaurant_id: UUID
    table_number: str
    capacity: int
    is_active: bool

    model_config = ConfigDict(from_attributes=True)
