# Python Won't Bite, Part 1
# Chapter 15: Object-Oriented Programming (OOP)
# 7. Real-Life OOP Example: A User

class User:
    def __init__(self, name, email):
        self.name = name
        self.email = email

    def greet(self):
        return f"Hello, {self.name}!"

u1 = User("Nishith", "nish@example.com")
print(u1.greet())        # Hello, Nishith!
