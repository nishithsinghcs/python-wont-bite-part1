# Python Won't Bite, Part 1
# Chapter 21: Regular Expressions
# 4. The Four Functions You Will Use

import re

m = re.search(r"\d+", "no numbers here")
if m:
    print(m.group())
else:
    print("nothing matched")
