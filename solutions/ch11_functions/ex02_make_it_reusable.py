# Python Won't Bite, Part 1
# Chapter 11: Functions
# Your Turn â€” 2. Make it reusable

def initials(full_name):
    """Turn a full name into dotted initials."""
    parts = full_name.split()
    letters = [p[0].upper() for p in parts]
    return ".".join(letters) + "."

print(initials("ada lovelace"))
print(initials("grace brewster murray hopper"))
