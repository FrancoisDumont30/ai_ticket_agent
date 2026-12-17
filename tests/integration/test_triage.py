from fastapi.testclient import TestClient

from ai_ticket_agent.api.main import app

client = TestClient(app)


def test_triage_200_status_code() -> None:

    payload = {"subject": "my_ticket", "body": "my_bode"}

    response = client.post("/triage", json=payload)

    assert response.status_code == 200


def test_empty_subject_send_422_code() -> None:

    payload = {"subject": "    ", "body": "my_bode"}

    response = client.post("/triage", json=payload)

    assert response.status_code == 422
