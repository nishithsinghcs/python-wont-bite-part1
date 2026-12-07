# Python Won't Bite, Part 1
# Chapter 15: Object-Oriented Programming (OOP)
# 9. Practice Example: A Student Record

class Student:
    def __init__(self, name, grade):
        self.name = name
        self.grade = grade

    def get_details(self):
        return f"{self.name} scored {self.grade}"

s = Student("John", "A")
print(s.get_details())   # John scored A
