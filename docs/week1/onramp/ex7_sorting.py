"""Exercise 7: sorting with a key function, and None."""

alerts = [("ALR-3", 4.0), ("ALR-4", 9.8), ("ALR-2", None), ("ALR-1", 9.8)]

print(sorted(alerts, key=lambda a: a[1] if a[1] is not None else -1.0, reverse=True))

print(sorted(alerts, key=lambda a: (a[1] is None, -(a[1] or 0.0), a[0])))

try:
    print(sorted(alerts, key=lambda a: a[1]))
except TypeError as err:
    print("TypeError:", err)
