# Python Won't Bite, Part 1
# Chapter 19: Loose Ends That Will Trip You Up
# 2. Slicing Lists, Not Just Strings

rows = [10, 20, 30, 40, 50, 60]

print(rows[:3])      # first three
print(rows[-2:])     # last two
print(rows[1:4])     # positions 1, 2, 3
print(rows[::2])     # every second item
print(rows[::-1])    # reversed


# Expected output:
#   [10, 20, 30]
#   [50, 60]
#   [20, 30, 40]
#   [10, 30, 50]
#   [60, 50, 40, 30, 20, 10]
