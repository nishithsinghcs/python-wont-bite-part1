# Python Won't Bite, Part 1
# Chapter 15: Object-Oriented Programming (OOP)
# Your Turn â€” 2. Inherit and override

class Employee:
    def __init__(self, name):
        self.name = name

    def describe(self):
        return f"{self.name} works here."

class Manager(Employee):
    def __init__(self, name, team_size):
        super().__init__(name)
        self.team_size = team_size

    def describe(self):
        return f"{self.name} manages {self.team_size} people."

for person in (Employee("Ana"), Manager("Ben", 6)):
    print(person.describe())
