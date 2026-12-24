import re
from functools import partial
from unittest.mock import Mock

from fastapi.testclient import TestClient

from ai_ticket_agent.api.main import app
from ai_ticket_agent.api.routes import triage


def test_triage_returns_its_decision_when_jsonl_write_fails(tmp_path, monkeypatch):
    # Le chemin cible est un dossier : impossible d'y ouvrir un fichier JSONL en écriture.
    save_ticket = partial(triage.append_ticket_record, file_path=str(tmp_path))
    monkeypatch.setattr(triage, "append_ticket_record", save_ticket)
    log_failure = Mock()
    monkeypatch.setattr(triage.logger, "exception", log_failure)

    response = TestClient(app).post("/triage/", json={"subject": "Question sur ma facture"})

    assert response.status_code == 200
    assert response.json() == {
        "category": "short description",
        "priority": "medium",
        "needs_human_review": True,
        "service": "Unknown",
    }
    log_failure.assert_called_once()
    assert re.fullmatch(r"[0-9a-f]{8}", log_failure.call_args.args[1])
