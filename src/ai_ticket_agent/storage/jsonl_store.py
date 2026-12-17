import json
from datetime import datetime, timezone
from pathlib import Path

from ai_ticket_agent.core.schemas import TicketIn, TicketOut


def append_ticket_record(
    ticket_id: str,
    ticket: TicketIn,
    decision: TicketOut,
    route: str,
    file_path: str = "data/tickets.jsonl",
) -> None:
    path = Path(file_path)
    path.parent.mkdir(parents=True, exist_ok=True)

    record = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "ticket_id": ticket_id,
        "route": route,
        "subject": ticket.subject,
        "body": ticket.body,
        "decision": decision.model_dump(),
    }

    with path.open("a", encoding="utf-8") as f:
        f.write(json.dumps(record, ensure_ascii=False) + "\n")
