# Python Won't Bite, Part 1
# Chapter 11: Functions
# 9. Nested Functions

def outer():
    def inner():
        print("Inside the inner function")
    inner()

outer()
