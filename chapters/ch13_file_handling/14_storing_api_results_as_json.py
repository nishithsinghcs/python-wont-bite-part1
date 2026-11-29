# Python Won't Bite, Part 1
# Chapter 13: File Handling
# 10. Real-Life Scenarios â€” Storing API results as JSON

import json

with open("response.json", "w") as f:
    json.dump({"status": "ok"}, f)
