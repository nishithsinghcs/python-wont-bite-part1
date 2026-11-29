# Python Won't Bite, Part 1
# Chapter 21: Regular Expressions
# Your Turn â€” 3. Split a name into parts

import re

m = re.match(r"(?P<last>\w+), (?P<first>\w+)", "Lovelace, Ada")
print(f"{m.group('first')} {m.group('last')}")
