import uuid

from sqlalchemy import (
    Column,
    String,
    Boolean,
    DateTime,
    ForeignKey,
    UniqueConstraint,
    func
)
from sqlalchemy.dialects.postgresql import UUID

from app.database.connection import Base


class Waiter(Base):
    __tablename__ = "waiters"

    __table_args__ = (
        UniqueConstraint(
            "restaurant_id",
            "waiter_code",
            name="uq_restaurant_waiter_code"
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

    waiter_code = Column(
        String(30),
        nullable=False
    )

    display_name = Column(
        String(100),
        nullable=False
    )

    is_active = Column(
        Boolean,
        nullable=False,
        default=False
    )

    created_at = Column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now()
    )
