import pandas as pd

from sqlalchemy import create_engine
from dotenv import load_dotenv

import os

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

engine = create_engine(DATABASE_URL)

query = "SELECT id, customer_name, issue_text, predicted_category, priority, status FROM tickets"

df = pd.read_sql(query, engine)

os.makedirs("datasets", exist_ok=True)

df.to_csv(
    "datasets/exported_tickets.csv",
    index=False
)

print("Tickets exported successfully ✅")