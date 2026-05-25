from fastapi import APIRouter

from pydantic import BaseModel

from app.agents.support_agent import (
    ask_support_agent
)

router = APIRouter(
    prefix="/agent",
    tags=["AI Agent"]
)


class AgentRequest(BaseModel):
    query: str


@router.post("/chat")
def chat_with_agent(
    request: AgentRequest
):

    response = ask_support_agent(
        request.query
    )

    return {
        "response": response
    }