# Python Won't Bite, Part 1
# Chapter 11: Functions
# 10. Anonymous Functions (lambda)

square = lambda x: x * x
print(square(6))              # 36

people = [("Ann", 32), ("Bob", 25)]
people.sort(key=lambda person: person[1])
print(people)                 # [('Bob', 25), ('Ann', 32)]
