# Python Won't Bite, Part 1
# Chapter 14: Exception Handling
# 8. Real-Life Scenarios â€” Preventing a crash during division

try:
    print(10 / 0)
except ZeroDivisionError:
    print("Cannot divide by zero.")
