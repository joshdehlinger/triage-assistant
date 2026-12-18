"""Exercise 3: a Pydantic model validates data when the object is created."""

from pydantic import BaseModel, ValidationError


class Finding(BaseModel):
    finding_id: str
    score: float
    tags: list[str] = []


a = Finding(finding_id="F-1", score=7.5)
print(a)

b = Finding(finding_id="F-2", score="6.1")
print(b.score, type(b.score).__name__)

try:
    Finding(finding_id="F-3", score="high")
except ValidationError as err:
    print(err.error_count(), "error:", err.errors()[0]["loc"], err.errors()[0]["type"])

try:
    Finding(score=1.0)
except ValidationError as err:
    print(err.errors()[0]["loc"], err.errors()[0]["type"])

c = Finding.model_validate({"finding_id": "F-4", "score": 2, "extra": "ignored?"})
print(c.model_dump())
