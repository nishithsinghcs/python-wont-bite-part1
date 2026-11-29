# Python Won't Bite, Part 1
# Chapter 16: The Shape of Real Data
# 4. Comprehensions, Properly

products = ["pen", "book", "mug"]

lengths = {p: len(p) for p in products}     # dict comprehension
initials = {p[0] for p in products}         # set comprehension

print(lengths)
print(sorted(initials))


# Expected output:
#   {'pen': 3, 'book': 4, 'mug': 3}
#   ['b', 'm', 'p']
