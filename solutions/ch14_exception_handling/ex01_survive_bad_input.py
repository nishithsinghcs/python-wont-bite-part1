# Python Won't Bite, Part 1
# Chapter 14: Exception Handling
# Your Turn â€” 1. Survive bad input

value = "twelve"

try:
    number = int(value)
except ValueError:
    print(f"Sorry, '{value}' is not a whole number. Try something like 12.")
else:
    print("Converted:", number)
