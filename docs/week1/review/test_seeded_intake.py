"""Tests the agent wrote for seeded_intake.py. They all pass."""

from pathlib import Path

from seeded_intake import load_alerts  # pyright: ignore[reportMissingImports]

GOOD = (
    '{"alert_id": "ALR-1", "timestamp": "2027-01-18T01:00:00Z", "source": "waf", '
    '"host": "web-01", "title": "SQLi", "cvss": 9.8, "cwe": "CWE-89", "cve": null}'
)
BAD_SOURCE = (
    '{"alert_id": "ALR-2", "timestamp": "2027-01-18T01:00:00Z", "source": "netflow", '
    '"host": "sw-01", "title": "Traffic", "cvss": 4.0, "cwe": null, "cve": null}'
)


def write(tmp_path: Path, *lines: str) -> Path:
    path = tmp_path / "alerts.jsonl"
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return path


def test_loads_a_valid_alert(tmp_path: Path) -> None:
    result = load_alerts(write(tmp_path, GOOD))
    assert len(result.alerts) == 1
    assert result.alerts[0].alert_id == "ALR-1"


def test_rejects_unknown_source(tmp_path: Path) -> None:
    result = load_alerts(write(tmp_path, GOOD, BAD_SOURCE))
    assert len(result.alerts) == 1
    assert any("unknown source" in r.reason for r in result.rejected)


def test_removes_duplicates(tmp_path: Path) -> None:
    result = load_alerts(write(tmp_path, GOOD, GOOD))
    assert len(result.alerts) == 1


def test_severity_of_loaded_alert(tmp_path: Path) -> None:
    result = load_alerts(write(tmp_path, GOOD))
    assert result.alerts[0].severity == "Critical"
