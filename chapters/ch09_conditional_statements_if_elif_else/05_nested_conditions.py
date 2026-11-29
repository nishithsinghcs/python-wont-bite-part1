# Python Won't Bite, Part 1
# Chapter 9: Conditional Statements (if / elif / else)
# 5. Nested Conditions

is_logged_in = True
is_admin = False

if is_logged_in:
    if is_admin:
        print("Welcome, administrator.")
    else:
        print("Welcome, user.")
else:
    print("Please log in.")
