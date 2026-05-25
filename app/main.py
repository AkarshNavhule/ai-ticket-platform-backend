from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routers.agent_router import router as agent_router
from app.routers.analytics_router import router as analytics_router
from app.routers.ticket_router import router as ticket_router

app = FastAPI()

app.include_router(ticket_router)
app.include_router(analytics_router)
app.include_router(agent_router)

origins = [
    "http://localhost:3000",
    "http://localhost:5173",
    "http://127.0.0.1:3000",
    "http://127.0.0.1:5173",
]

# 2. Add the CORS middleware to your FastAPI app
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
@app.get("/")
def home():
    return {
        "message": "AI Ticket Intelligence Platform Running"
    }