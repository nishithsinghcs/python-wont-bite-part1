# Python Won't Bite, Part 1
# Chapter 15: Object-Oriented Programming (OOP)
# 8. The Four Pillars of OOP â€” 2. Inheritance

class Animal:
    def speak(self):
        print("Animal sound")

class Dog(Animal):
    pass

d = Dog()
d.speak()                # Animal sound
