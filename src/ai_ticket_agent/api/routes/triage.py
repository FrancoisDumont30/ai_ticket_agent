import time
import uuid

from fastapi import APIRouter

from ai_ticket_agent.core.schemas import TicketIn, TicketOut
from ai_ticket_agent.monitoring.logger import logger
from ai_ticket_agent.storage.jsonl_store import append_ticket_record
from ai_ticket_agent.triage.rules import triage_rules

router = APIRouter(prefix="/triage", tags=["triage"])


@router.post("/")
def triage(ticket: TicketIn) -> TicketOut:
    start = time.perf_counter()
    ticket_id = getattr(ticket, "id", None) or str(uuid.uuid4())[:8]

    result = triage_rules(ticket)
    if result is not None:
        route = "rules"
        out = result
    else:
        route = "stub"
        out = TicketOut(
            category="unknown",
            priority="low",
            needs_human_review=True,
            service="Unknown",
        )

    # Une erreur d'écriture ne doit pas empêcher le retour de la décision.
    try:
        append_ticket_record(ticket_id, ticket, out, route)
    except OSError:
        logger.exception("Impossible d'enregistrer le ticket ticket_id=%s", ticket_id)

    duration_ms = (time.perf_counter() - start) * 1000

    # log
    logger.info(
        "ticket_id=%s route=%s needs_human_review=%s duration_ms=%.2f",
        ticket_id,
        route,
        out.needs_human_review,
        duration_ms,
    )

    return out
