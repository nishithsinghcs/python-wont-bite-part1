# Python Won't Bite, Part 1
# Chapter 17: Cleaning Messy Data
# Your Turn â€” 2. Work out a date range

from datetime import datetime

start = datetime.strptime("2026-01-15", "%Y-%m-%d")
end = datetime.strptime("2026-03-01", "%Y-%m-%d")

gap = end - start
print("days apart:", gap.days)
