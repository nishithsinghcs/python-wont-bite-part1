# Python Won't Bite, Part 1
# Chapter 17: Cleaning Messy Data
# 6. Date Arithmetic

from datetime import datetime, timedelta

start = datetime.strptime("2026-01-15", "%Y-%m-%d")
end = datetime.strptime("2026-03-01", "%Y-%m-%d")

gap = end - start
print("days between:", gap.days)

deadline = start + timedelta(days=30)
print("30 days later:", deadline.strftime("%Y-%m-%d"))


# Expected output:
#   days between: 45
#   30 days later: 2026-02-14
