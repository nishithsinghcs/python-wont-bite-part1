# Python Won't Bite, Part 1
# Chapter 6: Variables in Python
# Variable Naming Rules â€” Invalid Variable Names (These Are Syntax Errors)

2age = 20              # starts with a number
first-name = "Doe"     # hyphens not allowed (use an underscore)
my variable = 50       # spaces not allowed
class = "Math"         # reserved keyword (use class_ instead)
for = 10               # reserved keyword
def = "test"           # reserved keyword
user@name = "test"     # special characters not allowed
first.name = "John"    # dots not allowed


# verify: expect-error SyntaxError
