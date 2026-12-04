import pytest

from triage_assistant.severity import Severity, cvss_to_severity


@pytest.mark.parametrize(
    ("score", "expected"),
    [
        (0.0, Severity.NONE),
        (2.5, Severity.LOW),
        (5.0, Severity.MEDIUM),
        (7.5, Severity.HIGH),
        (9.8, Severity.CRITICAL),
    ],
)
def test_cvss_to_severity(score: float, expected: Severity) -> None:
    assert cvss_to_severity(score) == expected


def test_out_of_range_score_is_rejected() -> None:
    with pytest.raises(ValueError):
        cvss_to_severity(11.0)
