# Python Won't Bite, Part 1
# Chapter 13: File Handling
# 5. Creating a File Safely

with open("newfile.txt", "x") as f:
    f.write("Created only if it did not exist.")
