# Python Won't Bite, Part 1
# Chapter 10: Loops (for and while)
# Your Turn â€” 2. Find the biggest spender

spend = {"Ana": 240, "Ben": 185, "Cora": 310}

top_name = None
top_value = 0

for name, amount in spend.items():
    if amount > top_value:
        top_name = name
        top_value = amount

print(f"{top_name} spent the most: {top_value}")
