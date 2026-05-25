import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, text

from langchain_core.tools import tool
from langchain_openrouter import ChatOpenRouter
from langgraph.prebuilt import create_react_agent

# Load env
load_dotenv()

# Database connection
DATABASE_URL = os.getenv("DATABASE_URL")
engine = create_engine(DATABASE_URL)

# Initialize OpenRouter Chat Model
llm = ChatOpenRouter(
    model=os.getenv("OPENROUTER_MODEL"),
    api_key=os.getenv("OPENROUTER_API_KEY"),
    temperature=0.3,
    max_tokens=200
)

# --- TOOLS ---
@tool
def get_total_ticket_count() -> str:
    """Returns total number of tickets."""
    with engine.connect() as conn:
        result = conn.execute(text("SELECT COUNT(*) FROM tickets"))
        count = result.scalar()
    return f"Total tickets: {count}"

@tool
def get_high_priority_tickets() -> str:
    """Returns number of HIGH priority tickets."""
    with engine.connect() as conn:
        result = conn.execute(
            text("SELECT COUNT(*) FROM tickets WHERE priority='HIGH'")
        )
        count = result.scalar()
    return f"High priority tickets: {count}"

@tool
def get_billing_ticket_count() -> str:
    """Returns number of Billing tickets."""
    with engine.connect() as conn:
        result = conn.execute(
            text("SELECT COUNT(*) FROM tickets WHERE predicted_category='Billing'")
        )
        count = result.scalar()
    return f"Billing tickets: {count}"

tools = [
    get_total_ticket_count,
    get_high_priority_tickets,
    get_billing_ticket_count
]

# --- AGENT CREATION (LangGraph style) ---
agent_executor = create_react_agent(
    model=llm,
    tools=tools,
    prompt="You are a helpful customer support assistant with access to a ticket database."
)

# --- QUERY FUNCTION ---
def ask_support_agent(query: str) -> str:
    response = agent_executor.invoke({
        "messages": [{"role": "user", "content": query}]
    })
    # Extract the last AI message from response
    return response["messages"][-1].content


# --- EXAMPLE USAGE ---
if __name__ == "__main__":
    print(ask_support_agent("How many billing tickets do we have currently?"))
    print(ask_support_agent("How many high priority tickets are there?"))
    print(ask_support_agent("What is the total number of tickets?"))