# Python Won't Bite, Part 1
# Chapter 17: Cleaning Messy Data
# 3. Deciding What to Do With the Gaps

values = [1200.5, 980.0, None, None, 45.0]

dropped = [v for v in values if v is not None]
defaulted = [v if v is not None else 0 for v in values]
missing = sum(1 for v in values if v is None)

print("dropped  :", dropped)
print("defaulted:", defaulted)
print("missing  :", missing)


# Expected output:
#   dropped  : [1200.5, 980.0, 45.0]
#   defaulted: [1200.5, 980.0, 0, 0, 45.0]
#   missing  : 2
