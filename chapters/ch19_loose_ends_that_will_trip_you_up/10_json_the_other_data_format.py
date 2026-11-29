# Python Won't Bite, Part 1
# Chapter 19: Loose Ends That Will Trip You Up
# 4. JSON: the Other Data Format

import json

response = '''
{
  "store": "Downtown",
  "orders": [
    {"id": 1, "customer": {"name": "Ana"}, "total": 42.50},
    {"id": 2, "customer": {"name": "Ben"}, "total": 17.25}
  ]
}
'''

data = json.loads(response)

print("store:", data["store"])
print("orders:", len(data["orders"]))

for order in data["orders"]:
    name = order["customer"]["name"]
    print(f"  #{order['id']}  {name:<5} {order['total']:>7.2f}")

total = sum(order["total"] for order in data["orders"])
print(f"combined: {total:.2f}")


# Expected output:
#   store: Downtown
#   orders: 2
#     #1  Ana     42.50
#     #2  Ben     17.25
#   combined: 59.75
