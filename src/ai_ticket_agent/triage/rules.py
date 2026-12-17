import re

from ai_ticket_agent.core.schemas import TicketIn, TicketOut

SENSITIVE_KEYWORDS: dict[str, list[str]] = {
    "security_incident": [
        "hack",
        "hacked",
        "breach",
        "data leak",
        "unauthorized access",
        "data breach",
    ],
    "legal": ["lawyer", "attorney", "legal", "lawsuit", "legal action"],
}


SERVICE_KEYWORDS: dict[str, list[str]] = {
    "IT Support": [
        "password",
        "login",
        "vpn",
        "laptop",
        "wifi",
        "access",
        "account locked",
        "email",
    ],
    "Service Outages and Maintenance": [
        "outage",
        "down",
        "downtime",
        "maintenance",
        "unavailable",
        "offline",
        "503",
        "service disruption",
    ],
    "Human Resources": [
        "payroll",
        "salary",
        "vacation",
        "leave",
        "onboarding",
        "benefits",
        "contract",
        "recruitment",
        "hr",
    ],
    "Product Support": [
        "feature",
        "how to",
        "documentation",
        "usage",
        "configuration",
        "setup",
        "upgrade",
        "license",
    ],
    "Technical Support": [
        "bug",
        "error",
        "crash",
        "exception",
        "timeout",
        "api",
        "integration",
        "broken",
        "failed",
    ],
    "Billing and Payments": [
        "invoice",
        "billing",
        "payment",
        "refund",
        "charge",
        "credit card",
        "subscription",
        "receipt",
        "overcharged",
    ],
}


def contains_keyword(text: str, keyword: str) -> bool:
    normalized = text.lower()
    pattern = rf"\b{re.escape(keyword.lower())}\b"
    return re.search(pattern, normalized) is not None


def find_service(text: str, service_keywords: dict[str, list[str]]) -> str | None:
    for service, keywords in service_keywords.items():
        if any(contains_keyword(text, keyword) for keyword in keywords):
            return service

    return None


def triage_rules(ticket: TicketIn) -> TicketOut | None:

    texte = " ".join(p.lower() for p in (ticket.subject, ticket.body) if p)

    # 1. Sensitive case
    sensitive_case = find_service(texte, SENSITIVE_KEYWORDS)
    if sensitive_case:
        answer = TicketOut(
            category="sensitive",
            priority="high",
            needs_human_review=True,
            service="Unknown",
        )

        return answer

    # 2. Short body
    body_words = (ticket.body or "").split()
    if len(body_words) < 10:
        answer = TicketOut(
            category="short description",
            priority="medium",
            needs_human_review=True,
            service="Unknown",
        )

        return answer

    # 3. service keywords
    service_keywords = find_service(texte, SERVICE_KEYWORDS)
    if service_keywords:
        answer = TicketOut(
            category="service found",
            priority="medium",
            needs_human_review=False,
            service=service_keywords,
        )

        return answer

    # 4. None
    return None
