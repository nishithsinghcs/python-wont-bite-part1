# Python Won't Bite, Part 1
# Chapter 16: The Shape of Real Data
# 6. Grouping: The Move That Unlocks Everything

from collections import defaultdict

sales = [
    {"region": "North", "amount": 120.00},
    {"region": "South", "amount": 80.50},
    {"region": "North", "amount": 45.25},
]

totals = defaultdict(float)
for row in sales:
    totals[row["region"]] += row["amount"]

for region, amount in sorted(totals.items()):
    print(f"{region:<8} {amount:>8.2f}")


# Expected output:
#   North      165.25
#   South       80.50
