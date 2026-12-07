import pytest

from triage_assistant.severity import Severity, cvss_to_severity


@pytest.mark.parametrize(
    ("score", "expected"),
    [
        (0.0, Severity.NONE),
        (2.5, Severity.LOW),
        (3.9, Severity.LOW),
        (4.0, Severity.MEDIUM),
        (5.0, Severity.MEDIUM),
        (6.9, Severity.MEDIUM),
        (7.0, Severity.HIGH),
        (7.5, Severity.HIGH),
        (8.9, Severity.HIGH),
        (9.0, Severity.CRITICAL),
        (9.8, Severity.CRITICAL),
    ],
)
def test_cvss_to_severity(score: float, expected: Severity) -> None:
    assert cvss_to_severity(score) == expected


@pytest.mark.parametrize("score", [-0.1, 11.0])
def test_out_of_range_score_is_rejected(score: float) -> None:
    with pytest.raises(ValueError):
        cvss_to_severity(score)
