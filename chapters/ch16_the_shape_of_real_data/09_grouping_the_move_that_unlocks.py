# Python Won't Bite, Part 1
# Chapter 16: The Shape of Real Data
# 6. Grouping: The Move That Unlocks Everything

sales = [
    {"region": "North", "amount": 120.00},
    {"region": "South", "amount": 80.50},
    {"region": "North", "amount": 45.25},
]

totals = {}
for row in sales:
    region = row["region"]
    if region not in totals:
        totals[region] = 0
    totals[region] += row["amount"]

print(totals)


# Expected output:
#   {'North': 165.25, 'South': 80.5}
