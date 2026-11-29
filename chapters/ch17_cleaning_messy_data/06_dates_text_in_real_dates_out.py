# Python Won't Bite, Part 1
# Chapter 17: Cleaning Messy Data
# 5. Dates: Text In, Real Dates Out

from datetime import datetime

text = "2026-03-14"
date = datetime.strptime(text, "%Y-%m-%d")

print(date)
print("year:", date.year, "month:", date.month, "day:", date.day)
print("formatted:", date.strftime("%d %B %Y"))


# Expected output:
#   2026-03-14 00:00:00
#   year: 2026 month: 3 day: 14
#   formatted: 14 March 2026
