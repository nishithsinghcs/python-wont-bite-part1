# Python Won't Bite, Part 1
# Chapter 15: Object-Oriented Programming (OOP)
# 8. The Four Pillars of OOP â€” 2. Inheritance

class Animal:
    def __init__(self, name):
        self.name = name

class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__(name)  # let Animal set the name
        self.breed = breed  # then add what is new

d = Dog("Rex", "Beagle")
print(d.name, d.breed)    # Rex Beagle
