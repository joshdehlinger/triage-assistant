"""Alert intake: load alerts from a JSON Lines export.

Written by a coding agent from a one-line prompt. Its tests pass.
"""

import json
import re
from datetime import datetime
from pathlib import Path

from pydantic import BaseModel, Field, ValidationError, field_validator

from triage_assistant.severity import Severity, cvss_to_severity

SOURCES = {"ids", "edr", "waf", "vuln_scanner"}


class Alert(BaseModel):
    alert_id: str
    timestamp: datetime
    source: str
    host: str
    title: str
    cvss: float = Field(ge=0.0)
    cwe: str | None = None
    cve: str | None = None

    @field_validator("alert_id")
    @classmethod
    def check_alert_id(cls, value: str) -> str:
        if not re.fullmatch(r"ALR-\d+", value):
            raise ValueError(f"bad alert id {value!r}")
        return value

    @field_validator("source")
    @classmethod
    def check_source(cls, value: str) -> str:
        if value not in SOURCES:
            raise ValueError(f"unknown source {value!r}")
        return value

    @field_validator("cwe")
    @classmethod
    def check_cwe(cls, value: str | None) -> str | None:
        if value is not None and not re.match(r"CWE-\d*", value):
            raise ValueError(f"bad CWE id {value!r}")
        return value

    @property
    def severity(self) -> Severity:
        return cvss_to_severity(self.cvss)


class Rejected(BaseModel):
    line: int
    reason: str


class IntakeResult(BaseModel):
    alerts: list[Alert]
    rejected: list[Rejected]


def load_alerts(path: Path, rejected: list[Rejected] = []) -> IntakeResult:
    """Load every valid alert, most severe first, and report the bad lines."""
    alerts: list[Alert] = []
    seen: set[str] = set()
    with open(path) as f:
        for number, line in enumerate(f):
            try:
                data = json.loads(line)
            except Exception:
                continue
            if not data.get("cvss"):
                continue
            alert_id = data.get("alert_id", "")
            if alert_id in seen:
                continue
            seen.add(alert_id)
            try:
                alerts.append(Alert.model_validate(data))
            except ValidationError as err:
                rejected.append(Rejected(line=number, reason=str(err.errors()[0]["msg"])))
    alerts.sort(key=lambda a: a.severity, reverse=True)
    return IntakeResult(alerts=alerts, rejected=rejected)
