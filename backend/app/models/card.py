from sqlalchemy import Column, String, Float, DateTime, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from app.database import Base
import uuid
from datetime import datetime

class Card(Base):
    __tablename__ = "cards"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    name = Column(String, nullable=False)
    miles_per_dollar = Column(Float, default=1.0)
    annual_fee = Column(Float, default=0)
    created_at = Column(DateTime, default=datetime.utcnow)

    rates = relationship("CardCategoryRate", back_populates="card")

class CardCategoryRate(Base):
    __tablename__ = "card_category_rates"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    card_id = Column(UUID(as_uuid=True), ForeignKey("cards.id"), nullable=False)
    category_id = Column(UUID(as_uuid=True), ForeignKey("categories.id"), nullable=False)
    multiplier = Column(Float, nullable=False, default=1.0)

    card = relationship("Card", back_populates="rates")