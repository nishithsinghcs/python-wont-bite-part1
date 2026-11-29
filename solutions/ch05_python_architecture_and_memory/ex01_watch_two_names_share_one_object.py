# Python Won't Bite, Part 1
# Chapter 5: Python Architecture and Memory Management
# Your Turn â€” 1. Watch two names share one object

first = [1, 2, 3]
second = first

second.append(4)

print("first  ->", first)
print("second ->", second)
print("same object?", first is second)
