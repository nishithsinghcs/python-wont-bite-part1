# Python Won't Bite, Part 1
# Chapter 21: Regular Expressions
# Your Turn â€” 1. Pull the numbers out

import re

text = "Invoice 4471 for 3 items, total $89.50"
print(re.findall(r"\d+\.?\d*", text))
