# Python Won't Bite, Part 1
# Chapter 21: Regular Expressions
# 6. Real Cleaning Jobs â€” Checking the shape of an identifier

import re

codes = ["INV-2026-001", "INV-26-1", "ORD-2026-002"]

for code in codes:
    if re.fullmatch(r"INV-\d{4}-\d{3}", code):
        print(code, "valid")
    else:
        print(code, "rejected")


# Expected output:
#   INV-2026-001 valid
#   INV-26-1 rejected
#   ORD-2026-002 rejected
