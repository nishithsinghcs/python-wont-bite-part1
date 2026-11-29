# Python Won't Bite, Part 1
# Chapter 11: Functions
# 5. Default Parameter Values

def greet(name="Guest"):
    print("Hello,", name)

greet()              # Hello, Guest
greet("Nish")        # Hello, Nish
