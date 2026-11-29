# Python Won't Bite, Part 1
# Chapter 15: Object-Oriented Programming (OOP)
# 5. The __init__() Constructor

class Car:
    def __init__(self, brand, color):
        self.brand = brand
        self.color = color

car1 = Car("Tesla", "Black")
print(car1.brand, car1.color)    # Tesla Black
