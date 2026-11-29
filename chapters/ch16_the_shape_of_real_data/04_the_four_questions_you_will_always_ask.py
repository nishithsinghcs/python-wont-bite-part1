# Python Won't Bite, Part 1
# Chapter 16: The Shape of Real Data
# 3. The Four Questions You Will Always Ask

amounts = [120.0, 80.5, 45.25]
regions = ["North", "South", "North"]

print("total   :", sum(amounts))
print("count   :", len(amounts))
print("average :", round(sum(amounts) / len(amounts), 2))
print("largest :", max(amounts))
print("smallest:", min(amounts))
print("unique regions:", sorted(set(regions)))


# Expected output:
#   total   : 245.75
#   count   : 3
#   average : 81.92
#   largest : 120.0
#   smallest: 45.25
#   unique regions: ['North', 'South']
