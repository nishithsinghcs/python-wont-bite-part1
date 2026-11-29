# Python Won't Bite, Part 1
# Chapter 16: The Shape of Real Data
# 4. Comprehensions, Properly

sales = [
    {"region": "North", "amount": 120.00},
    {"region": "South", "amount": 80.50},
    {"region": "North", "amount": 45.25},
]

# filter rows
north = [row for row in sales if row["region"] == "North"]

# transform rows
with_tax = [{**row, "with_tax": round(row["amount"] * 1.08, 2)} for row in sales]

print("north rows:", len(north))
print("first with tax:", with_tax[0])


# Expected output:
#   north rows: 2
#   first with tax: {'region': 'North', 'amount': 120.0, 'with_tax': 129.6}
