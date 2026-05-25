from sqlalchemy import Column, Integer, String, Text, DateTime
from datetime import datetime

from app.core.database import Base


class Ticket(Base):
    __tablename__ = "tickets"

    id = Column(Integer, primary_key=True, index=True)

    customer_name = Column(String(100), nullable=False)

    issue_text = Column(Text, nullable=False)

    predicted_category = Column(String(50), nullable=True)

    priority = Column(String(20), nullable=True)

    status = Column(String(20), default="OPEN")

    created_at = Column(DateTime, default=datetime.utcnow())

    ai_reply = Column(Text)

