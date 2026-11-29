# Python Won't Bite, Part 1
# Chapter 10: Loops (for and while)
# Your Turn â€” 1. Total up a cart

prices = [12.99, 4.50, 23.00, 8.75]

total = 0
for price in prices:
    total += price

print(f"Loop total: {total:.2f}")
print(f"sum() total: {sum(prices):.2f}")
