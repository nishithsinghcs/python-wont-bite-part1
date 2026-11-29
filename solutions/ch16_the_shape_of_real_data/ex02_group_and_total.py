# Python Won't Bite, Part 1
# Chapter 16: The Shape of Real Data
# Your Turn â€” 2. Group and total

from collections import defaultdict

sales = [
    {"region": "North", "amount": 120.0},
    {"region": "South", "amount": 80.5},
    {"region": "North", "amount": 45.25},
]

by_region = defaultdict(float)
for row in sales:
    by_region[row["region"]] += row["amount"]

for region, total in sorted(by_region.items(), key=lambda kv: kv[1], reverse=True):
    print(f"{region:<8} {total:>8.2f}")
