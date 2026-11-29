# Python Won't Bite, Part 1
# Chapter 19: Loose Ends That Will Trip You Up
# 1. Generator Expressions: the Brackets You Can Leave Out

gen = (n for n in [1, 2, 3])

print(sum(gen))    # 6
print(sum(gen))    # 0 - the generator is already used up
