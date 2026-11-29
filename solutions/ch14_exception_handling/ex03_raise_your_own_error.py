# Python Won't Bite, Part 1
# Chapter 14: Exception Handling
# Your Turn â€” 3. Raise your own error

def set_price(amount):
    if amount < 0:
        raise ValueError("A price cannot be negative")
    return amount

try:
    set_price(-10)
except ValueError as e:
    print("Rejected:", e)
