# Python Won't Bite, Part 1
# Chapter 21: Regular Expressions
# 4. The Four Functions You Will Use

import re

text = "North 120, South 80, East 45"

print(re.findall(r"\d+", text))
print(re.search(r"\d+", text).group())
print(re.sub(r"\d+", "X", text))
print(re.split(r",\s*", text))


# Expected output:
#   ['120', '80', '45']
#   120
#   North X, South X, East X
#   ['North 120', 'South 80', 'East 45']
