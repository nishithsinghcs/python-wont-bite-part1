# Python Won't Bite, Part 1
# Chapter 8: Operators
# 7. Identity Operators

x = [1, 2]
y = [1, 2]
print(x == y)        # True  - the same values
print(x is y)        # False - two different list objects

status = None
if status is None:
    print("No data yet")
