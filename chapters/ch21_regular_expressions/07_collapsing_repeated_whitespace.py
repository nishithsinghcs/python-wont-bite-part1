# Python Won't Bite, Part 1
# Chapter 21: Regular Expressions
# 6. Real Cleaning Jobs â€” Collapsing repeated whitespace

import re

messy = "North    Region\t\tSales"
print(re.sub(r"\s+", " ", messy))


# Expected output:
#   North Region Sales
