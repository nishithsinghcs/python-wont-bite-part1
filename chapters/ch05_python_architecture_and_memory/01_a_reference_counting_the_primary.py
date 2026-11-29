# Python Won't Bite, Part 1
# Chapter 5: Python Architecture and Memory Management
# How Garbage Collection Works â€” A) Reference Counting — the Primary Mechanism

x = [1, 2, 3]    # reference count = 1
y = x            # reference count = 2
del x            # reference count = 1
