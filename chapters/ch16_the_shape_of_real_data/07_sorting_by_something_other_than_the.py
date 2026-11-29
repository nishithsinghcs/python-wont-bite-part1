# Python Won't Bite, Part 1
# Chapter 16: The Shape of Real Data
# 5. Sorting by Something Other Than the Obvious

sales = [
    {"product": "Notebook", "amount": 120.00},
    {"product": "Pen",      "amount": 80.50},
    {"product": "Lamp",     "amount": 245.25},
]

by_amount = sorted(sales, key=lambda row: row["amount"], reverse=True)

for row in by_amount:
    print(f"{row['product']:<10} {row['amount']:>8.2f}")


# Expected output:
#   Lamp         245.25
#   Notebook     120.00
#   Pen           80.50
