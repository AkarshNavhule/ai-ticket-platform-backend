from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.ticket_model import Ticket

from app.services.ticket_service import create_ticket_service, get_all_tickets_service

from app.schemas.ticket_schema import (
    TicketCreate,
    TicketResponse
)

router = APIRouter(
    prefix="/tickets",
    tags=["Tickets"]
)


@router.post("/", response_model=TicketResponse)
def create_ticket(
        ticket: TicketCreate,
        db: Session = Depends(get_db)
):
    return create_ticket_service(db, ticket)


@router.post("/", response_model=TicketResponse)
def get_ticket(
        db: Session = Depends(get_db)
):
    return get_all_tickets_service(db)