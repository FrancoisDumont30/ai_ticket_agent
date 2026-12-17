from ai_ticket_agent.core.schemas import TicketIn, TicketOut
from ai_ticket_agent.triage.rules import triage_rules


def test_sensitive_triage_with_short_body() -> None:
    my_ticket = TicketIn(subject="", body="my tailor is attorney")

    good_answer = TicketOut(
        category="sensitive",
        priority="high",
        needs_human_review=True,
        service="Unknown",
    )

    assert triage_rules(my_ticket) == good_answer


def test_short_body() -> None:
    my_ticket = TicketIn(subject="", body="my flower needs water")

    good_answer = TicketOut(
        category="short description",
        priority="medium",
        needs_human_review=True,
        service="Unknown",
    )

    assert triage_rules(my_ticket) == good_answer


def test_service_keyword() -> None:

    texte = "my " * 20
    texte += "billing"

    my_ticket = TicketIn(subject="", body=texte)

    good_answer = TicketOut(
        category="service found",
        priority="medium",
        needs_human_review=False,
        service="Billing and Payments",
    )

    assert triage_rules(my_ticket) == good_answer


def test_triage_returns_none() -> None:
    texte = "my " * 20

    my_ticket = TicketIn(subject="", body=texte)

    assert triage_rules(my_ticket) is None


def test_no_substring_false_positive() -> None:
    # "access" is in "IT Support" keywords
    # "inaccessible" should not return "IT Support" because it has 'access' in it

    texte = ("my " * 20) + "inaccessible"
    ticket = TicketIn(subject="", body=texte)

    assert triage_rules(ticket) is None
