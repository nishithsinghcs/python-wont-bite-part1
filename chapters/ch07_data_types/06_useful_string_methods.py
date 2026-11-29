# Python Won't Bite, Part 1
# Chapter 7: Data Types
# 4. String (str) — Text Data â€” Useful String Methods

text = "  Hello Python  "

print(text.strip())          # Hello Python  - removes outer spaces
print(text.strip().upper())  # HELLO PYTHON
print(text.strip().lower())  # hello python
print("a,b,c".split(","))    # ['a', 'b', 'c']
print("-".join(["a", "b"]))  # a-b
print("Python".replace("Py", "My"))   # Mython
print("Python".startswith("Py"))      # True
print(len("Python"))                  # 6
