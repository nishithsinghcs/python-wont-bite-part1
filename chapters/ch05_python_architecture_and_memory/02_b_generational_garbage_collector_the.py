# Python Won't Bite, Part 1
# Chapter 5: Python Architecture and Memory Management
# How Garbage Collection Works â€” B) Generational Garbage Collector — the Secondary Mechanism

a = []
b = []
a.append(b)
b.append(a)      # a and b now reference each other
