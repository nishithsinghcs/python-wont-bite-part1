# Python Won't Bite, Part 1
# Chapter 11: Functions
# 7. Variable-Length Arguments (*args and **kwargs)

def total(*numbers):
    return sum(numbers)

print(total(1, 2, 3, 4))      # 10
