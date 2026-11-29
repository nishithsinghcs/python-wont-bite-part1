# Python Won't Bite, Part 1
# Chapter 13: File Handling
# 9. Working With Directories

import os

os.mkdir("myfolder")          # create a folder
print(os.listdir("."))        # list the current folder
os.rmdir("myfolder")          # remove an EMPTY folder
