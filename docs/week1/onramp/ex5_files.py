"""Exercise 5: reading a JSON Lines file, one JSON object per line."""

import json
from pathlib import Path

path = Path("data") / "sample_alerts.jsonl"
lines = path.read_text(encoding="utf-8").splitlines()
print(len(lines), "lines")

for number, line in enumerate(lines, start=1):
    if number > 3:
        break
    record = json.loads(line)
    print(number, record["alert_id"], record.get("cve"), record.get("missing", "default"))

bad = 0
for line in lines:
    try:
        json.loads(line)
    except json.JSONDecodeError:
        bad += 1
print(bad, "lines are not valid JSON")
