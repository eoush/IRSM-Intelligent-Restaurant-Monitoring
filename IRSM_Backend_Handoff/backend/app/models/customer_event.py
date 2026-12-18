import uuid

from sqlalchemy import (
    Column,
    String,
    Integer,
    DateTime,
    Float,
    ForeignKey,
    CheckConstraint,
    func
)
from sqlalchemy.dialects.postgresql import UUID

from app.database.connection import Base


class CustomerEvent(Base):
    __tablename__ = "customer_events"

    __table_args__ = (
        CheckConstraint(
            "customers_per_table > 0",
            name="ck_customers_positive"
        ),
        CheckConstraint(
            "actual_wait_time_minutes IS NULL OR actual_wait_time_minutes >= 0",
            name="ck_actual_wait_nonnegative"
        ),
    )

    id = Column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4
    )

    event_id = Column(
        String(100),
        nullable=False,
        unique=True,
        index=True
    )

    restaurant_id = Column(
        UUID(as_uuid=True),
        ForeignKey("restaurants.id"),
        nullable=False,
        index=True
    )

    table_id = Column(
        UUID(as_uuid=True),
        ForeignKey("tables.id"),
        nullable=False,
        index=True
    )

    timestamp = Column(
        DateTime(timezone=True),
        nullable=False
    )

    seated_at = Column(
        DateTime(timezone=True),
        nullable=False
    )

    service_started_at = Column(
        DateTime(timezone=True),
        nullable=True
    )

    customers_per_table = Column(
        Integer,
        nullable=False
    )

    occupied_tables = Column(
        Integer,
        nullable=False
    )

    waiting_tables = Column(
        Integer,
        nullable=False
    )

    active_waiters = Column(
        Integer,
        nullable=False
    )

    total_customers = Column(
        Integer,
        nullable=False
    )

    actual_wait_time_minutes = Column(
        Float,
        nullable=True
    )

    status = Column(
        String(30),
        nullable=False,
        default="waiting",
        index=True
    )

    created_at = Column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now()
    )
