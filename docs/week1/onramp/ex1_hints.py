"""Exercise 1: type hints are not checked when the program runs."""

from triage_assistant.severity import cvss_to_severity


def double(x: int) -> int:
    return x * 2


print(double(4))
print(double("ab"))
print(cvss_to_severity(7))
try:
    print(cvss_to_severity("7.5"))
except TypeError as err:
    print("TypeError:", err)
