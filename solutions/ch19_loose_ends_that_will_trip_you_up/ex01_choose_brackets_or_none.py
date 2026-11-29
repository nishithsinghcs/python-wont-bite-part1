# Python Won't Bite, Part 1
# Chapter 19: Loose Ends That Will Trip You Up
# Your Turn â€” 1. Choose brackets or none

totals = [float(n) for n in range(1, 100001)]

grand_total = sum(t for t in totals)          # generator: used once
doubled = [t * 2 for t in totals]             # list: kept for reuse

print(f"grand total: {grand_total:,.0f}")
print("first three doubled:", doubled[:3])
