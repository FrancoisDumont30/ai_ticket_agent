import pytest
from pydantic import ValidationError

from ai_ticket_agent.core.schemas import TicketIn


def test_ticket_in_valid_cases() -> None:
    valid_cases = [
        ("Panne login", "Impossible de me connecter"),
        ("   ", "Impossible de me connecter"),
        (None, "Impossible de me connecter"),
        ("Panne login", "   "),
        ("Panne login", None),
    ]

    for subject, body in valid_cases:
        ticket = TicketIn(subject=subject, body=body)
        assert bool(ticket.subject or ticket.body)


def test_ticket_in_invalid_cases() -> None:
    invalid_cases = [
        (None, None),
        ("", ""),
        ("   ", "   "),
        (None, "   "),
    ]

    for subject, body in invalid_cases:
        with pytest.raises(ValidationError):
            TicketIn(subject=subject, body=body)
