# Python Won't Bite, Part 1
# Chapter 14: Exception Handling
# 3. Catching Any Error

try:
    x = int("abc")
except Exception as e:
    print("Error:", e)
