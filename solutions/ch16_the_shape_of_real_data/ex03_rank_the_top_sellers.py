# Python Won't Bite, Part 1
# Chapter 16: The Shape of Real Data
# Your Turn â€” 3. Rank the top sellers

from collections import Counter

products = ["pen", "book", "pen", "mug", "book", "pen", "lamp"]
counts = Counter(products)

for name, times in counts.most_common(3):
    print(f"{name:<6} {times}")
