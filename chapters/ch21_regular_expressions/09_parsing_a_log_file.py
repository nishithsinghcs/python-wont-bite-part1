# Python Won't Bite, Part 1
# Chapter 21: Regular Expressions
# 6. Real Cleaning Jobs â€” Parsing a log file

import re
from collections import Counter

log = """2026-03-14 10:02 INFO  started
2026-03-14 10:05 ERROR disk full
2026-03-14 10:06 WARN  retrying
2026-03-14 10:09 ERROR disk full"""

levels = re.findall(r"\d{4}-\d{2}-\d{2} \d{2}:\d{2} (\w+)", log)
print(Counter(levels).most_common())


# Expected output:
#   [('ERROR', 2), ('INFO', 1), ('WARN', 1)]
