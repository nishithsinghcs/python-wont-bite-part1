# Python Won't Bite, Part 1
# Chapter 19: Loose Ends That Will Trip You Up
# 1. Generator Expressions: the Brackets You Can Leave Out

numbers = range(1, 1_000_001)

# This builds a list of a million numbers first, then adds them up.
total_list = sum([n for n in numbers])

# This never builds the list at all - it adds as it goes.
total_gen = sum(n for n in numbers)

print(total_list == total_gen)


# Expected output:
#   True
