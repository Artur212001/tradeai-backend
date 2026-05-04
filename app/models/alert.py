from sqlalchemy import Column, String, Float, Boolean, DateTime, ForeignKey, Enum
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from datetime import datetime
import uuid, enum
from app.core.database import Base

class AlertType(str, enum.Enum):
    PATTERN   = "pattern"
    PRICE     = "price"
    PORTFOLIO = "portfolio"

class AlertStatus(str, enum.Enum):
    PENDING = "pending"
    SENT    = "sent"
    FAILED  = "failed"

class Alert(Base):
    __tablename__ = "alerts"

    id          = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id     = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    ticker      = Column(String, nullable=False, index=True)
    alert_type  = Column(Enum(AlertType), default=AlertType.PATTERN)
    pattern     = Column(String)
    direction   = Column(String)
    confidence  = Column(Float)
    price_at    = Column(Float)
    entry_price = Column(Float, nullable=True)
    target      = Column(Float, nullable=True)
    stop_loss   = Column(Float, nullable=True)
    status      = Column(Enum(AlertStatus), default=AlertStatus.PENDING)
    sent_at     = Column(DateTime, nullable=True)
    created_at  = Column(DateTime, default=datetime.utcnow)

    user = relationship("User", back_populates="alerts")