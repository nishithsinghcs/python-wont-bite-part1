# Python Won't Bite, Part 1
# Chapter 13: File Handling
# 8. Deleting a File

import os

if os.path.exists("oldfile.txt"):
    os.remove("oldfile.txt")
