# Python Won't Bite, Part 1
# Chapter 19: Loose Ends That Will Trip You Up
# Your Turn â€” 4. Dig into nested JSON

import json

text = '''
{"order_id": 77, "items": [
   {"product": {"name": "Pen"},  "price": 1.20, "qty": 3},
   {"product": {"name": "Lamp"}, "price": 24.99, "qty": 1}
]}
'''

data = json.loads(text)

for item in data["items"]:
    print(f"{item['product']['name']:<6} {item['price']:>6.2f} x{item['qty']}")

total = sum(i["price"] * i["qty"] for i in data["items"])
print(f"order total: {total:.2f}")
