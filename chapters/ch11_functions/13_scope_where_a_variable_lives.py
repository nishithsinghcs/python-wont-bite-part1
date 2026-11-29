# Python Won't Bite, Part 1
# Chapter 11: Functions
# 11. Scope: Where a Variable Lives

message = "global"      # global scope

def show():
    message = "local"   # a different, local variable
    print(message)

show()                  # local
print(message)          # global
