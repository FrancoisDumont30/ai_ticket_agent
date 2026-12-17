from fastapi import APIRouter

from ai_ticket_agent.core.schemas import TicketIn

router = APIRouter(prefix="/triage", tags=["triage"])


@router.post("/")
def triage(ticket: TicketIn) -> dict[str, str]:
    """Health check endpoint to verify the API is running."""

    _ = ticket.subject
    _ = ticket.body

    return {"result": "stub"}
