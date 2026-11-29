# Python Won't Bite, Part 1
# Chapter 19: Loose Ends That Will Trip You Up
# 1. Generator Expressions: the Brackets You Can Leave Out

numbers = [1, 2, 3, 4]

as_list = [n * 2 for n in numbers]        # a list comprehension
as_generator = (n * 2 for n in numbers)   # a generator expression

print(as_list)
print(as_generator)
print(sum(as_generator))


# Expected output:
#   [2, 4, 6, 8]
#   <generator object <genexpr> at 0x7f0000000000>
#   20
