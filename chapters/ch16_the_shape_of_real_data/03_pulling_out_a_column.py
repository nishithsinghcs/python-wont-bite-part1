# Python Won't Bite, Part 1
# Chapter 16: The Shape of Real Data
# 2. Pulling Out a Column

sales = [
    {"region": "North", "amount": 120.00},
    {"region": "South", "amount": 80.50},
    {"region": "North", "amount": 45.25},
]

amounts = [row["amount"] for row in sales]
regions = [row["region"] for row in sales]

print(amounts)
print(regions)


# Expected output:
#   [120.0, 80.5, 45.25]
#   ['North', 'South', 'North']
