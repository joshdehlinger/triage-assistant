"""Exercise 2: StrEnum members are also strings."""

from triage_assistant.severity import Severity

print(Severity.HIGH == "High")
print(Severity("Critical"))
print(Severity.HIGH.value, Severity.HIGH.name)

levels = [Severity.LOW, Severity.CRITICAL, Severity.MEDIUM, Severity.HIGH]
print(sorted(levels))

order = list(Severity)
print(sorted(levels, key=order.index, reverse=True))
