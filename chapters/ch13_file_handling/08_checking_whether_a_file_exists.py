# Python Won't Bite, Part 1
# Chapter 13: File Handling
# 7. Checking Whether a File Exists

from pathlib import Path

if Path("data.txt").exists():
    print("File found!")
