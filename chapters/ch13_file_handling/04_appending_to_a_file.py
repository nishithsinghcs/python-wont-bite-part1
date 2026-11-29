# Python Won't Bite, Part 1
# Chapter 13: File Handling
# 4. Appending to a File

with open("notes.txt", "a") as f:
    f.write("\nAdded a new line!")
