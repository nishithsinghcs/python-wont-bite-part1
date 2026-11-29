# Python Won't Bite, Part 1
# Chapter 12: Modules and Packages
# Your Turn â€” 2. Build your own module

# --- this would live in helpers.py ---
def shout(text):
    """Return text loudly."""
    return text.upper() + "!"

# --- this would live in main.py ---
# from helpers import shout
print(shout("we are getting somewhere"))
