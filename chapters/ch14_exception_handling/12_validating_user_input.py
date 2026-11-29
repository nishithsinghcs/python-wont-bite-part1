# Python Won't Bite, Part 1
# Chapter 14: Exception Handling
# 8. Real-Life Scenarios â€” Validating user input

try:
    age = int(input("Enter age: "))
except ValueError:
    print("Invalid input - please enter a whole number.")


# verify: stdin 'abc\n'
