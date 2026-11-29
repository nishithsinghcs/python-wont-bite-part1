# Python Won't Bite, Part 1
# Chapter 10: Loops (for and while)
# 8. Looping with an Index: enumerate()

fruits = ["apple", "banana", "mango"]

for index, fruit in enumerate(fruits, start=1):
    print(f"{index}. {fruit}")


# Expected output:
#   1. apple
#   2. banana
#   3. mango
