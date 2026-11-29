# Python Won't Bite, Part 1
# Chapter 21: Regular Expressions
# 7. Compile It When You Use It Often

import re

number = re.compile(r"\d+")

rows = ["order 12", "order 340", "order 7"]
print([number.search(r).group() for r in rows])


# Expected output:
#   ['12', '340', '7']
