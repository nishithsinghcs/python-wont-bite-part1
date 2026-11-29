# Python Won't Bite, Part 1
# Chapter 11: Functions
# 8. Passing One Function's Output to Another

def square(x):
    return x * x

def double(x):
    return x * 2

print(double(square(5)))      # 50
