import uuid

from sqlalchemy import (
    Column,
    String,
    Integer,
    Boolean,
    ForeignKey,
    UniqueConstraint
)
from sqlalchemy.dialects.postgresql import UUID

from app.database.connection import Base


class Table(Base):
    __tablename__ = "tables"

    __table_args__ = (
        UniqueConstraint(
            "restaurant_id",
            "table_number",
            name="uq_restaurant_table_number"
        ),
    )

    id = Column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4
    )

    restaurant_id = Column(
        UUID(as_uuid=True),
        ForeignKey("restaurants.id"),
        nullable=False,
        index=True
    )

    table_number = Column(
        String(20),
        nullable=False
    )

    capacity = Column(
        Integer,
        nullable=False
    )

    is_active = Column(
        Boolean,
        nullable=False,
        default=True
    )
