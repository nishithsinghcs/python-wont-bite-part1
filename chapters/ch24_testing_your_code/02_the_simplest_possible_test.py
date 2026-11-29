# Python Won't Bite, Part 1
# Chapter 24: Testing Your Code
# 2. The Simplest Possible Test

def add(a, b):
    return a - b          # a bug

try:
    assert add(2, 3) == 5, "add() should return the sum"
except AssertionError as e:
    print("caught:", e)


# Expected output:
#   caught: add() should return the sum
