from typing import Literal

from pydantic import BaseModel, ConfigDict, model_validator


class TicketIn(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    subject: str | None = None
    body: str | None = None

    @model_validator(mode="after")
    def au_moins_un(self) -> "TicketIn":
        if not self.subject and not self.body:
            raise ValueError("subject ou body obligatoire")
        return self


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
