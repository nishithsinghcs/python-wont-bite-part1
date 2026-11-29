# Python Won't Bite, Part 1
# Chapter 22: Talking to APIs
# 2. Your First Request

import requests

response = requests.get("https://api.example.com/sales")

print(response.status_code)
data = response.json()


# verify: network  (calls a placeholder URL, not run automatically)
