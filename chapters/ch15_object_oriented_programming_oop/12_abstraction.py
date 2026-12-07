# Python Won't Bite, Part 1
# Chapter 15: Object-Oriented Programming (OOP)
# 8. The Four Pillars of OOP â€” 4. Abstraction

from abc import ABC, abstractmethod

class Vehicle(ABC):
    @abstractmethod
    def start(self):
        pass

class Motorcycle(Vehicle):
    def start(self):
        print("Kick start!")

Motorcycle().start()     # Kick start!
