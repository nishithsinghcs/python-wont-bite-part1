# Python Won't Bite, Part 1
# Chapter 16: The Shape of Real Data
# 7. Counting Things

from collections import Counter

products = ["pen", "book", "pen", "mug", "book", "pen"]
counts = Counter(products)

print(counts["pen"])
print(counts.most_common(2))


# Expected output:
#   3
#   [('pen', 3), ('book', 2)]
