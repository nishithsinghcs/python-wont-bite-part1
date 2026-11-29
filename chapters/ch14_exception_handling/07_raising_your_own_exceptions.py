# Python Won't Bite, Part 1
# Chapter 14: Exception Handling
# 6. Raising Your Own Exceptions

def set_age(age):
    if age < 0:
        raise ValueError("Age cannot be negative")
    return age

try:
    set_age(-5)
except ValueError as e:
    print("Rejected:", e)        # Rejected: Age cannot be negative
