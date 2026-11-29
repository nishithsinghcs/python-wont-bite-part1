# Python Won't Bite, Part 1
# Chapter 21: Regular Expressions
# 2. Your First Pattern

import re

text = "Order 10294 shipped on 2026-03-14"

match = re.search(r"\d+", text)

print(match.group())
print(match.start(), match.end())


# Expected output:
#   10294
#   6 11
