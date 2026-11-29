# Python Won't Bite, Part 1
# Chapter 16: The Shape of Real Data
# Your Turn â€” 1. Turn rows into an answer

sales = [
    {"region": "North", "amount": 120.0},
    {"region": "South", "amount": 80.5},
    {"region": "North", "amount": 45.25},
]

total = sum(row["amount"] for row in sales)
regions = {row["region"] for row in sales}

print(f"revenue: {total:.2f}")
print("regions:", len(regions))
