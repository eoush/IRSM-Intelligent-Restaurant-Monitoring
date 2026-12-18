import uuid

from sqlalchemy import (
    Column,
    DateTime,
    Float,
    ForeignKey,
    String,
    Boolean,
    CheckConstraint,
    func
)
from sqlalchemy.dialects.postgresql import UUID

from app.database.connection import Base


class Prediction(Base):
    __tablename__ = "predictions"

    __table_args__ = (
        CheckConstraint(
            "predicted_wait_time_minutes >= 0",
            name="ck_predicted_wait_nonnegative"
        ),
        CheckConstraint(
            "delay_threshold_minutes >= 0",
            name="ck_delay_threshold_nonnegative"
        ),
    )

    id = Column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4
    )

    event_id = Column(
        String(100),
        ForeignKey("customer_events.event_id"),
        nullable=False,
        index=True
    )

    predicted_wait_time_minutes = Column(
        Float,
        nullable=False
    )

    risk_level = Column(
        String(20),
        nullable=False
    )

    delay_threshold_minutes = Column(
        Float,
        nullable=False,
        default=10.0
    )

    is_high_delay_risk = Column(
        Boolean,
        nullable=False
    )

    model_version = Column(
        String(50),
        nullable=True
    )

    predicted_at = Column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now()
    )
