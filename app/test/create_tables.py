from app.core.database import engine, Base

from app.models.ticket_model import Ticket


Base.metadata.create_all(bind=engine)

print("Tables created successfully ✅")