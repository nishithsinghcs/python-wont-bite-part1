# Python Won't Bite, Part 1
# Chapter 13: File Handling
# 10. Real-Life Scenarios â€” Reading a CSV file properly

import csv

with open("data.csv", newline="") as f:
    reader = csv.reader(f)
    for row in reader:
        print(row)
