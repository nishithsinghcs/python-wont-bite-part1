# Python Won't Bite, Part 1
# Chapter 24: Testing Your Code
# 8. Comparing Floats Needs Care

import pytest

total = 0.1 + 0.2
assert total == pytest.approx(0.3)

print("approx assertion passed")


# Expected output:
#   approx assertion passed
