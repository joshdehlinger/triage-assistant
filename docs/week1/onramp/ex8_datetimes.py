"""Exercise 8: time zones. 'Aware' datetimes have one; 'naive' ones don't."""

from datetime import datetime

aware = datetime.fromisoformat("2027-01-18T01:12:44Z")
naive = datetime.fromisoformat("2027-01-18T02:05:00")
eastern = datetime.fromisoformat("2027-01-18T01:20:30-05:00")

print(aware.tzinfo, naive.tzinfo)
print(eastern > aware)

try:
    print(naive < aware)
except TypeError as err:
    print("TypeError:", err)

try:
    datetime.fromisoformat("yesterday 2am")
except ValueError as err:
    print("ValueError:", err)
