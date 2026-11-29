# Python Won't Bite, Part 1
# Chapter 17: Cleaning Messy Data
# Your Turn â€” 1. Clean a messy column

raw_prices = [" 1,200.50 ", "980", "n/a", ""]

clean = []
for value in raw_prices:
    text = value.strip().replace(",", "")
    try:
        clean.append(float(text))
    except ValueError:
        continue

print("kept:", clean)
print(f"total: {sum(clean):.2f}")
