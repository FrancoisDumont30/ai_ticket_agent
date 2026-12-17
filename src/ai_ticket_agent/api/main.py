from fastapi import FastAPI

from ai_ticket_agent.api.routes.health import router as health_router

app = FastAPI()


@app.get("/")
def read_root():
    return {"message": "Welcome to the AI Ticket Agent"}


app.include_router(health_router)
