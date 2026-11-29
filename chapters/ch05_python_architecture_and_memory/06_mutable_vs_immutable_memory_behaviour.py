# Python Won't Bite, Part 1
# Chapter 5: Python Architecture and Memory Management
# Basics of the Python Memory Model â€” Mutable vs Immutable Memory Behaviour

x = "hello"
x = x + " world"     # a NEW string object is created

lst = [1, 2]
lst.append(3)        # the SAME list is updated
