# Python Won't Bite, Part 1
# Chapter 19: Loose Ends That Will Trip You Up
# 2. Slicing Lists, Not Just Strings

original = [1, 2, 3]
copy = original[:]

copy.append(4)

print("original:", original)
print("copy    :", copy)


# Expected output:
#   original: [1, 2, 3]
#   copy    : [1, 2, 3, 4]
