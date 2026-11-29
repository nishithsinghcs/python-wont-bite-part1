# Python Won't Bite, Part 1
# Chapter 16: The Shape of Real Data
# 1. A Dataset Is a List of Dictionaries

sales = [
    {"region": "North", "product": "Notebook", "amount": 120.00},
    {"region": "South", "product": "Pen",      "amount": 80.50},
    {"region": "North", "product": "Lamp",     "amount": 45.25},
]

print("rows:", len(sales))
print("first row:", sales[0])
print("first region:", sales[0]["region"])


# Expected output:
#   rows: 3
#   first row: {'region': 'North', 'product': 'Notebook', 'amount': 120.0}
#   first region: North
