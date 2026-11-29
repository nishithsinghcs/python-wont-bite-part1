# Python Won't Bite, Part 1
# Chapter 14: Exception Handling
# 8. Real-Life Scenarios â€” Handling an invalid API response

import json

response = "{not valid json}"

try:
    data = json.loads(response)
except json.JSONDecodeError:
    print("Invalid JSON!")
