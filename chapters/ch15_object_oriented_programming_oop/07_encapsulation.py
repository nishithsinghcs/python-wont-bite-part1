# Python Won't Bite, Part 1
# Chapter 15: Object-Oriented Programming (OOP)
# 8. The Four Pillars of OOP â€” 1. Encapsulation

class BankAccount:
    def __init__(self):
        self.__balance = 0           # private attribute

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit must be positive")
        self.__balance += amount

    def get_balance(self):
        return self.__balance

account = BankAccount()
account.deposit(100)
print(account.get_balance())         # 100
