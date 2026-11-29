# Python Won't Bite, Part 1
# Chapter 13: File Handling
# 2. Reading a File

with open("data.txt", "r") as f:
    content = f.read()
    print(content)
