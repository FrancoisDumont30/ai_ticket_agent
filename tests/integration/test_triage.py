from fastapi.testclient import TestClient

from ai_ticket_agent.api.main import app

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
