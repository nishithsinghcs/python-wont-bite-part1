# Python Won't Bite, Part 1
# Chapter 17: Cleaning Messy Data
# 7. Bucketing by Month

from collections import defaultdict

rows = [
    ("2026-01-05", 100.0),
    ("2026-01-22", 250.0),
    ("2026-02-11", 75.5),
]

by_month = defaultdict(float)
for date_text, amount in rows:
    by_month[date_text[:7]] += amount

for month in sorted(by_month):
    print(month, f"{by_month[month]:>8.2f}")


# Expected output:
#   2026-01   350.00
#   2026-02    75.50
