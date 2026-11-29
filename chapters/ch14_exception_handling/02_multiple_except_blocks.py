# Python Won't Bite, Part 1
# Chapter 14: Exception Handling
# 2. Multiple except Blocks

x = 0

try:
    result = 10 / x
except ZeroDivisionError:
    print("Cannot divide by zero!")
except NameError:
    print("Variable not defined!")
