# Python Won't Bite, Part 1
# Chapter 21: Regular Expressions
# 5. Groups: Pulling Out the Pieces

import re

line = "2026-03-14 ERROR disk usage at 91%"

m = re.search(r"(\d{4})-(\d{2})-(\d{2})", line)

print("whole match:", m.group())
print("year :", m.group(1))
print("month:", m.group(2))
print("day  :", m.group(3))


# Expected output:
#   whole match: 2026-03-14
#   year : 2026
#   month: 03
#   day  : 14
