# Python Won't Bite, Part 1
# Chapter 9: Conditional Statements (if / elif / else)
# 4. Combining Conditions

age = 25
has_license = True

if age >= 18 and has_license:
    print("You can drive.")

day = "Sunday"
if day == "Saturday" or day == "Sunday":
    print("It's the weekend!")

is_banned = False
if not is_banned:
    print("Welcome back.")
