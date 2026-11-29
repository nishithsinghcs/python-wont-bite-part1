# Python Won't Bite, Part 1
# Chapter 14: Exception Handling
# 7. Custom Exception Classes

class AgeError(Exception):
    """Raised when an age value is invalid."""
    pass

def register(age):
    if age < 0:
        raise AgeError("Invalid age!")

try:
    register(-3)
except AgeError as e:
    print("Caught:", e)          # Caught: Invalid age!
