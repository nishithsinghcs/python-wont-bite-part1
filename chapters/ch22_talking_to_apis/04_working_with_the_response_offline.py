# Python Won't Bite, Part 1
# Chapter 22: Talking to APIs
# 5. Working With the Response Offline

import json

# this is what response.json() would have given you
raw = '''
{
  "status": "ok",
  "page": 1,
  "results": [
    {"id": 1, "region": "North", "amount": 120.00, "customer": {"name": "Ana"}},
    {"id": 2, "region": "South", "amount": 80.50,  "customer": {"name": "Ben"}},
    {"id": 3, "region": "North", "amount": 45.25,  "customer": {"name": "Cora"}}
  ]
}
'''

data = json.loads(raw)
rows = data["results"]

print("status :", data["status"])
print("rows   :", len(rows))

total = sum(r["amount"] for r in rows)
print(f"total  : {total:.2f}")

for r in rows:
    print(f"  {r['customer']['name']:<5} {r['region']:<6} {r['amount']:>7.2f}")


# Expected output:
#   status : ok
#   rows   : 3
#   total  : 245.75
#     Ana   North   120.00
#     Ben   South    80.50
#     Cora  North    45.25
