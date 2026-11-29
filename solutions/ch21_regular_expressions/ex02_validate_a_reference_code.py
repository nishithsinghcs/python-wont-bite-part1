# Python Won't Bite, Part 1
# Chapter 21: Regular Expressions
# Your Turn â€” 2. Validate a reference code

import re

for code in ["ABC-1234", "AB-1234", "ABC-12345"]:
    ok = re.fullmatch(r"[A-Z]{3}-\d{4}", code)
    print(f"{code:<10} {'valid' if ok else 'rejected'}")
