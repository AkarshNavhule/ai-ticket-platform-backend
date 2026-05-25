from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional


# Request schema for creating ticket
class TicketCreate(BaseModel):
    customer_name: str = Field(min_length=2, max_length=100)
    issue_text: str


# Response schema
class TicketResponse(BaseModel):
    id: int
    customer_name: str
    issue_text: str
    predicted_category: Optional[str]
    priority: Optional[str]
    status: str
    created_at: datetime
    ai_reply: Optional[str]

    class Config:
        from_attributes = True