# Python Won't Bite, Part 1
# Chapter 14: Exception Handling
# 4. try / except / else

try:
    value = int("10")
except ValueError:
    print("Error converting!")
else:
    print("Conversion successful:", value)
