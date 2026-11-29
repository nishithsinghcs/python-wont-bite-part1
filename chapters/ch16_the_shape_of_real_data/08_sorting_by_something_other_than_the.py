# Python Won't Bite, Part 1
# Chapter 16: The Shape of Real Data
# 5. Sorting by Something Other Than the Obvious

sales = [
    {"product": "Notebook", "amount": 120.00},
    {"product": "Lamp",     "amount": 245.25},
]

best = max(sales, key=lambda row: row["amount"])
print("best seller:", best["product"])


# Expected output:
#   best seller: Lamp
