# Python Won't Bite, Part 1
# Chapter 9: Conditional Statements (if / elif / else)
# 9. Real-Life Scenarios â€” Validating input

username = "nish"

if len(username) < 3:
    print("Username is too short.")
elif len(username) > 20:
    print("Username is too long.")
else:
    print("Username looks good.")
