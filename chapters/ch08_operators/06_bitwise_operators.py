# Python Won't Bite, Part 1
# Chapter 8: Operators
# 5. Bitwise Operators

read = 0b100
write = 0b010
execute = 0b001

permission = read | write        # 0b110 - has read and write
print(bin(permission))           # 0b110
print(bool(permission & read))   # True - is read allowed?
