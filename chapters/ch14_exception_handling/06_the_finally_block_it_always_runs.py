# Python Won't Bite, Part 1
# Chapter 14: Exception Handling
# 5. The finally Block — It Always Runs

try:
    with open("data.txt", "r") as f:
        print(f.read())
except FileNotFoundError:
    print("File not found!")
