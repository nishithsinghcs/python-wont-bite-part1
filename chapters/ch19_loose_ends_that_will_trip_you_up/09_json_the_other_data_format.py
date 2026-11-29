# Python Won't Bite, Part 1
# Chapter 19: Loose Ends That Will Trip You Up
# 4. JSON: the Other Data Format

import json

text = '{"name": "Ada", "scores": [88, 92], "active": true}'

data = json.loads(text)

print(type(data))
print(data["name"])
print(data["scores"][1])
print(data["active"])


# Expected output:
#   <class 'dict'>
#   Ada
#   92
#   True
