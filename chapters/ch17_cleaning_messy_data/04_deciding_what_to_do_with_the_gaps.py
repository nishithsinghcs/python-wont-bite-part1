# Python Won't Bite, Part 1
# Chapter 17: Cleaning Messy Data
# 3. Deciding What to Do With the Gaps

cleaned = [1200.5, 980.0, None, None, 45.0]

usable = [v for v in cleaned if v is not None]
missing = len(cleaned) - len(usable)

print(f"usable values : {len(usable)}")
print(f"missing values: {missing}")
print(f"total         : {sum(usable):,.2f}")


# Expected output:
#   usable values : 3
#   missing values: 2
#   total         : 2,225.50
