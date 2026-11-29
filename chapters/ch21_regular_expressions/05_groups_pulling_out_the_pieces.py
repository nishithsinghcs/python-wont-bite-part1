# Python Won't Bite, Part 1
# Chapter 21: Regular Expressions
# 5. Groups: Pulling Out the Pieces

import re

line = "2026-03-14 ERROR disk usage at 91%"

pattern = r"(?P<date>\d{4}-\d{2}-\d{2}) (?P<level>\w+) (?P<message>.+)"
m = re.search(pattern, line)

print(m.group("date"))
print(m.group("level"))
print(m.group("message"))


# Expected output:
#   2026-03-14
#   ERROR
#   disk usage at 91%
