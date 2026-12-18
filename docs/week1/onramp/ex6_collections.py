"""Exercise 6: comprehensions and dictionaries."""

scores = {"ALR-1": 9.8, "ALR-2": None, "ALR-3": 4.0, "ALR-4": 7.0}

high = [aid for aid, s in scores.items() if s is not None and s >= 7.0]
print(high)

by_id: dict[str, str] = {}
for aid, host in [("ALR-1", "web-01"), ("ALR-2", "db-01"), ("ALR-1", "web-02")]:
    by_id[aid] = host
print(by_id)

first_seen: dict[str, str] = {}
for aid, host in [("ALR-1", "web-01"), ("ALR-2", "db-01"), ("ALR-1", "web-02")]:
    first_seen.setdefault(aid, host)
print(first_seen)

counts = {level: 0 for level in ("Critical", "High", "None")}
counts["High"] += 1
print(counts)
