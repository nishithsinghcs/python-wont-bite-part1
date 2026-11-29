# Python Won't Bite, Part 1
# Chapter 17: Cleaning Messy Data
# 4. Tidying Text

raw_regions = ["North", "north", " NORTH ", "South"]

tidy = [r.strip().title() for r in raw_regions]

print(tidy)
print("unique:", sorted(set(tidy)))


# Expected output:
#   ['North', 'North', 'North', 'South']
#   unique: ['North', 'South']
