import uuid

from sqlalchemy import (
    Column,
    Integer,
    DateTime,
    ForeignKey,
    CheckConstraint,
    func
)
from sqlalchemy.dialects.postgresql import UUID

from app.database.connection import Base


class OccupancySnapshot(Base):
    __tablename__ = "occupancy_snapshots"

    __table_args__ = (
        CheckConstraint(
            "occupied_tables >= 0",
            name="ck_occupied_tables_nonnegative"
        ),
        CheckConstraint(
            "waiting_tables >= 0",
            name="ck_waiting_tables_nonnegative"
        ),
        CheckConstraint(
            "total_customers >= 0",
            name="ck_total_customers_nonnegative"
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

    occupied_tables = Column(
        Integer,
        nullable=False
    )

    waiting_tables = Column(
        Integer,
        nullable=False
    )

    total_customers = Column(
        Integer,
        nullable=False
    )

    recorded_at = Column(
        DateTime(timezone=True),
        nullable=False
    )

    created_at = Column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now()
    )
