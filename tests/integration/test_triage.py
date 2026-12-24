import json
import re
from functools import partial

from fastapi.testclient import TestClient

from ai_ticket_agent.api.main import app
from ai_ticket_agent.api.routes import triage

client = TestClient(app)


def test_triage_returns_200_when_subject_is_blank_but_body_present() -> None:
    response = client.post(
        "/triage",
        json={"subject": "   ", "body": "Erreur paiement"},
    )
    assert response.status_code == 200


def test_triage_returns_422_when_both_fields_are_blank() -> None:
    response = client.post(
        "/triage",
        json={"subject": "   ", "body": "   "},
    )
    assert response.status_code == 422


def test_triage_records_an_internal_ticket_id(tmp_path, monkeypatch) -> None:
    ticket_file = tmp_path / "tickets.jsonl"
    save_ticket = partial(triage.append_ticket_record, file_path=str(ticket_file))
    monkeypatch.setattr(triage, "append_ticket_record", save_ticket)

    ticket = {"subject": "Question sur ma facture", "body": "Merci de m'aider"}
    response = client.post("/triage/", json=ticket)

    assert response.status_code == 200
    record = json.loads(ticket_file.read_text(encoding="utf-8"))
    assert re.fullmatch(r"[0-9a-f]{8}", record["ticket_id"])
    assert record["subject"] == ticket["subject"]
    assert record["body"] == ticket["body"]
    assert "ticket_id" not in response.json()
