# Python Won't Bite, Part 1
# Chapter 11: Functions
# 7. Variable-Length Arguments (*args and **kwargs)

def details(**info):
    print(info)

details(name="John", age=30, city="Dallas")


# Expected output:
#   {'name': 'John', 'age': 30, 'city': 'Dallas'}
