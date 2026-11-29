# Python Won't Bite, Part 1
# Chapter 5: Python Architecture and Memory Management
# Basics of the Python Memory Model â€” Small Integers Are Cached (“Interning”)

a = int("1000")
b = int("1000")
print(a is b)      # False - two separate objects
print(a == b)      # True  - but equal values
