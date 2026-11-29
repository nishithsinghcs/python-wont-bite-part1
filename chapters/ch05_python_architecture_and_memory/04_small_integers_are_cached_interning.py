# Python Won't Bite, Part 1
# Chapter 5: Python Architecture and Memory Management
# Basics of the Python Memory Model â€” Small Integers Are Cached (“Interning”)

a = 5
b = 5
print(id(a) == id(b))    # True - the same cached object
