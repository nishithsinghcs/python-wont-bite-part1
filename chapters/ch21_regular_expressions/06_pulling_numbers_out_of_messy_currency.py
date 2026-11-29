# Python Won't Bite, Part 1
# Chapter 21: Regular Expressions
# 6. Real Cleaning Jobs â€” Pulling numbers out of messy currency

import re

raw = ["$1,200.50", "USD 980", "n/a", "45.00 dollars"]

for value in raw:
    m = re.search(r"\d[\d,]*\.?\d*", value)
    if m:
        print(value, "->", float(m.group().replace(",", "")))
    else:
        print(value, "-> no number found")


# Expected output:
#   $1,200.50 -> 1200.5
#   USD 980 -> 980.0
#   n/a -> no number found
#   45.00 dollars -> 45.0
