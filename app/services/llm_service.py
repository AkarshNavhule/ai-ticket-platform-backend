import os

from dotenv import load_dotenv

from langchain_openrouter import ChatOpenRouter

from langchain_core.prompts import ChatPromptTemplate

# Load environment variables
load_dotenv()

# Initialize OpenRouter model
llm = ChatOpenRouter(
    model=os.getenv("OPENROUTER_MODEL"),

    api_key=os.getenv("OPENROUTER_API_KEY"),

    temperature=0.3,

    max_tokens=200
)


def generate_ai_reply(
    issue_text: str,
    category: str,
    priority: str,
    similar_tickets: list
):
    print("similar tickets",similar_tickets)
    prompt = ChatPromptTemplate.from_template(
        """
You are an AI customer support assistant.

Generate a professional customer support response.

Ticket Category:
{category}

Priority:
{priority}

Customer Issue:
{issue_text}

Similar Past Tickets:
{similar_tickets}

Rules:
- Be empathetic
- Be concise
- Mention next steps
- Sound professional
"""
    )

    chain = prompt | llm

    response = chain.invoke({
        "issue_text": issue_text,
        "category": category,
        "priority": priority,
        "similar_tickets": similar_tickets
    })

    return response.content