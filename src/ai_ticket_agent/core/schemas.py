from typing import Literal

from pydantic import BaseModel, ConfigDict, field_validator


class TicketIn(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    subject: str
    body: str

    @field_validator("subject", "body")
    @classmethod
    def not_blank(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("must not be blank")
        return value.strip()


class TicketOut(BaseModel):
    category: str
    priority: Literal["low", "medium", "high"]
    needs_human_review: bool
    service: Literal[
        "IT Support",
        "Service Outages and Maintenance",
        "Human Resources",
        "Product Support",
        "Technical Support",
        "Billing and Payments",
        "Technical Support",
        "Unknown",
    ]
