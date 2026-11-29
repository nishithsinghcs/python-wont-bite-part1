# Python Won't Bite, Part 1
# Chapter 24: Testing Your Code
# 8. Comparing Floats Needs Care

from math import isclose

total = 0.1 + 0.2

print("exact equality :", total == 0.3)
print("isclose        :", isclose(total, 0.3))


# Expected output:
#   exact equality : False
#   isclose        : True
