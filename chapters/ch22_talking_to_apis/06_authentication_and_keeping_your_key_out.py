# Python Won't Bite, Part 1
# Chapter 22: Talking to APIs
# 7. Authentication, and Keeping Your Key Out of the Code

import os
import requests

api_key = os.environ["SALES_API_KEY"]

headers = {"Authorization": f"Bearer {api_key}"}
response = requests.get("https://api.example.com/sales",
                        headers=headers, timeout=10)


# verify: network  (calls a placeholder URL, not run automatically)
