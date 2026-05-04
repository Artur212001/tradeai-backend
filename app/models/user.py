from sqlalchemy import Column, String, Boolean, DateTime, Enum
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from datetime import datetime
import uuid, enum
from app.core.database import Base

class PlanType(str, enum.Enum):
    FREE         = "free"
    PRO          = "pro"
    PROFESSIONAL = "professional"

class User(Base):
    __tablename__ = "users"

    id         = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    email      = Column(String, unique=True, nullable=False, index=True)
    username   = Column(String, unique=True, nullable=False)
    hashed_pw  = Column(String, nullable=False)
    plan       = Column(Enum(PlanType), default=PlanType.FREE)
    is_active  = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    alerts    = relationship("Alert", back_populates="user")