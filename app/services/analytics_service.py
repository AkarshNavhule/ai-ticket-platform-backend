from sqlalchemy.orm import Session
from sqlalchemy import func

from app.models.ticket_model import Ticket


def get_ticket_summary_service(
    db: Session
):

    total_tickets = db.query(Ticket).count()

    high_priority_tickets = (
        db.query(Ticket)
        .filter(Ticket.priority == "HIGH")
        .count()
    )

    open_tickets = (
        db.query(Ticket)
        .filter(Ticket.status == "OPEN")
        .count()
    )

    return {
        "total_tickets": total_tickets,
        "high_priority_tickets": high_priority_tickets,
        "open_tickets": open_tickets
    }


def get_category_distribution_service(
    db: Session
):

    results = (
        db.query(
            Ticket.predicted_category,
            func.count(Ticket.id)
        )
        .group_by(Ticket.predicted_category)
        .all()
    )

    return [
        {
            "category": category,
            "count": count
        }
        for category, count in results
    ]