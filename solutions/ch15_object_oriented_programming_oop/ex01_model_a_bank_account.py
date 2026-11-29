# Python Won't Bite, Part 1
# Chapter 15: Object-Oriented Programming (OOP)
# Your Turn â€” 1. Model a bank account

class SavingsAccount:
    def __init__(self, opening_balance=0):
        self.__balance = opening_balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit must be positive")
        self.__balance += amount

    def get_balance(self):
        return self.__balance

account = SavingsAccount(100)
account.deposit(50)
print("balance:", account.get_balance())
