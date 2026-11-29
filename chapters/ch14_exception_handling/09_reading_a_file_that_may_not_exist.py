# Python Won't Bite, Part 1
# Chapter 14: Exception Handling
# 8. Real-Life Scenarios â€” Reading a file that may not exist

try:
    with open("missing.txt") as f:
        data = f.read()
except FileNotFoundError:
    print("File is missing!")
