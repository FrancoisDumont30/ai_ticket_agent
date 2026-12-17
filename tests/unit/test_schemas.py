import pytest
from pydantic import ValidationError

from ai_ticket_agent.core.schemas import TicketIn


def test_subject_full_of_spaces_raises_error() -> None:
    with pytest.raises(ValidationError, match="subject"):
        TicketIn(
            subject="      ",
            body="real text",
        )
