# Python Won't Bite, Part 1
# Chapter 22: Talking to APIs
# 6. Passing Parameters

import requests

params = {"region": "North", "from": "2026-01-01", "limit": 100}

response = requests.get("https://api.example.com/sales",
                        params=params, timeout=10)


# verify: network  (calls a placeholder URL, not run automatically)
