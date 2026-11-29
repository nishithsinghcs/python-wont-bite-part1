# Python Won't Bite, Part 1
# Chapter 8: Operators
# 6. Membership Operators

fruits = ["apple", "banana"]
print("apple" in fruits)          # True
print("mango" not in fruits)      # True

registered_emails = ["a@mail.com"]
email = "a@mail.com"
if email in registered_emails:
    print("Already registered!")
