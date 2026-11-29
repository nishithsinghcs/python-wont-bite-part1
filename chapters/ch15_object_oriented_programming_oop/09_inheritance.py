# Python Won't Bite, Part 1
# Chapter 15: Object-Oriented Programming (OOP)
# 8. The Four Pillars of OOP â€” 2. Inheritance

# --- setup (not printed in the book): the Animal class from the previous example ---
class Animal:
    def speak(self):
        print("Animal sound")
# --- book example starts here ---

class Cat(Animal):
    def speak(self):
        print("Meow")

Cat().speak()            # Meow
