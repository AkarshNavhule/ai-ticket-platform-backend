from sqlalchemy.orm import Session

from app.core.logger import logger
from app.models.ticket_model import Ticket
from app.schemas.ticket_schema import TicketCreate
from app.services.llm_service import generate_ai_reply
from ml.predictor import predict_ticket_category
from ml.priority_engine import predict_priority
from ml.vector_store import search_similar_tickets, add_ticket_to_vector_store


def create_ticket_service(
        db :Session,
        ticket : TicketCreate

):
    # ML prediction
    try:

        logger.info(
            f"Creating ticket for {ticket.customer_name}"
        )

        # ML category prediction
        predicted_category = predict_ticket_category(
            ticket.issue_text
        )

        logger.info(
            f"Predicted category: {predicted_category}"
        )

        # Priority prediction
        predicted_priority = predict_priority(
            ticket.issue_text
        )

        logger.info(
            f"Predicted priority: {predicted_priority}"
        )

        similar_tickets = search_similar_tickets(
            ticket.issue_text
        )

        # Generate AI reply
        ai_reply = generate_ai_reply(
            issue_text=ticket.issue_text,
            category=predicted_category,
            priority=predicted_priority,
            similar_tickets=similar_tickets
        )

        # Create DB object
        new_ticket = Ticket(
            customer_name=ticket.customer_name,
            issue_text=ticket.issue_text,
            predicted_category=predicted_category,
            priority=predicted_priority,
            ai_reply = ai_reply

        )

        db.add(new_ticket)

        db.commit()

        add_ticket_to_vector_store(
            ticket.issue_text
        )

        db.refresh(new_ticket)

        logger.info(
            f"Ticket created successfully with ID {new_ticket.id}"
        )

        return new_ticket

    except Exception as e:

        logger.error(
            f"Error creating ticket: {str(e)}"
        )

        raise e

def get_all_tickets_service(
    db: Session
):
    tickets = db.query(Ticket).all()
    return tickets

