# Python Won't Bite, Part 1
# Chapter 14: Exception Handling
# 1. Basic try / except

try:
    num = int(input("Enter a number: "))
except ValueError:
    print("That's not a valid number!")


# verify: stdin 'abc\n'
