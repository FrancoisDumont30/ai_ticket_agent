from fastapi import FastAPI

from ai_ticket_agent.api.routes.health import router as health_router
from ai_ticket_agent.api.routes.triage import router as triage_router

app = FastAPI()


@app.get("/")
def read_root():
    return {"message": "Welcome to the AI Ticket Agent"}


app.include_router(health_router)

app.include_router(triage_router)
