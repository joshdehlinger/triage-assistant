"""Exercise 4: optional fields, constraints and a custom validator."""

import re

from pydantic import BaseModel, Field, ValidationError, field_validator


class Ticket(BaseModel):
    ticket_id: str
    score: float | None = Field(default=None, ge=0.0, le=10.0)

    @field_validator("ticket_id")
    @classmethod
    def check_id(cls, value: str) -> str:
        if not re.fullmatch(r"TKT-\d+", value):
            raise ValueError(f"bad ticket id {value!r}")
        return value


print(Ticket(ticket_id="TKT-7"))
print(Ticket(ticket_id="TKT-8", score=None).score is None)

for data in ({"ticket_id": "TKT-9", "score": 10.5}, {"ticket_id": "tkt-10"}):
    try:
        Ticket.model_validate(data)
    except ValidationError as err:
        print(err.errors()[0]["msg"])
