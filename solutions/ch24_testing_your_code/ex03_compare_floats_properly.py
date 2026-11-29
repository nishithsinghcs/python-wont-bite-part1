# Python Won't Bite, Part 1
# Chapter 24: Testing Your Code
# Your Turn â€” 3. Compare floats properly

from math import isclose

total = 0.1 + 0.1 + 0.1

print("exact :", total == 0.3)
assert isclose(total, 0.3)
print("isclose assertion passed")
