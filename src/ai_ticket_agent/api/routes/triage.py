from fastapi import APIRouter

from ai_ticket_agent.core.schemas import TicketIn, TicketOut
from ai_ticket_agent.triage.rules import triage_rules

router = APIRouter(prefix="/triage", tags=["triage"])


@router.post("/")
def triage(ticket: TicketIn) -> TicketOut | dict[str, str]:
    """Health check endpoint to verify the API is running."""

    result = triage_rules(ticket)

    if result:
        return result

    else:
        return {"result": "stub"}
