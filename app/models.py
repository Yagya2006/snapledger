from sqlalchemy import Column, Integer, String, Float, DateTime
from sqlalchemy.sql import func
from .database import Base
class Transaction(Base):
    __tablename__ = "transactions"
    id = Column(Integer, primary_key=True, index=True)
    merchant=Column(String, index=True)
    amount = Column(Float, index=True)
    date = Column(DateTime(timezone=True), server_default=func.now())
    category = Column(String, index=True)
    raw_text = Column(String, index=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())