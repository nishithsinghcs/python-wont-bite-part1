# Python Won't Bite, Part 1
# Chapter 7: Data Types
# 6. Tuple (tuple) — Ordered, Immutable Collection

row = ("north", [1, 2, 3])

row[1].append(4)     # fine - the list inside is still mutable
print(row)           # ('north', [1, 2, 3, 4])

row[1] = [9]         # TypeError - this is what a tuple forbids


# verify: expect-error TypeError
