# Python Won't Bite, Part 1
# Chapter 13: File Handling
# 7. Checking Whether a File Exists

import os

if os.path.exists("data.txt"):
    print("File found!")
else:
    print("Not found!")
