# Python Won't Bite, Part 1
# Chapter 22: Talking to APIs
# 10. The Other Side of the Wire

import requests

url = "http://127.0.0.1:8000/sales/North"
response = requests.get(url, timeout=10)

print(response.status_code)
print(response.json())


# verify: server main:app
# Expected output:
#   200
#   {'region': 'North', 'total': 48210.5}
