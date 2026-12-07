"""Map CVSS base scores to qualitative severity ratings.

Week 0 smoke-test module: small enough to read in a minute, real enough to
grow into the severity logic of the triage assistant in later weeks.
Ratings follow the CVSS v3.x/v4.0 qualitative severity scale.
"""

from enum import StrEnum


class Severity(StrEnum):
    NONE = "None"
    LOW = "Low"
    MEDIUM = "Medium"
    HIGH = "High"
    CRITICAL = "Critical"


def cvss_to_severity(score: float) -> Severity:
    """Return the qualitative severity for a CVSS base score (0.0-10.0)."""
    if not 0.0 <= score <= 10.0:
        raise ValueError(f"CVSS score must be between 0.0 and 10.0, got {score}")
    if score == 0.0:
        return Severity.NONE
    if score < 4.0:
        return Severity.LOW
    if score < 7.0:
        return Severity.MEDIUM
    if score < 9.0:
        return Severity.HIGH
    return Severity.CRITICAL

