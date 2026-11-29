# Python Won't Bite, Part 1
# Chapter 13: File Handling
# 6. Reading and Writing Binary Files

with open("photo.jpg", "rb") as f:
    data = f.read()

with open("copy.jpg", "wb") as f:
    f.write(data)
