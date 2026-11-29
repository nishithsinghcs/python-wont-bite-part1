# Python Won't Bite, Part 1
# Chapter 20: Working in a Notebook
# Your Turn â€” 2. Find out where you are

import os

print("working folder:", os.getcwd())
print("files here    :", sorted(os.listdir("."))[:5])
