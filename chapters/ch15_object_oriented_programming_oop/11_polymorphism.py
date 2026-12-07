# Python Won't Bite, Part 1
# Chapter 15: Object-Oriented Programming (OOP)
# 8. The Four Pillars of OOP â€” 3. Polymorphism

class Dog:
    def speak(self):
        return "Bark"

class Cat:
    def speak(self):
        return "Meow"

for pet in (Dog(), Cat()):
    print(pet.speak())


# Expected output:
#   Bark
#   Meow
