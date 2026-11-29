# Python Won't Bite, Part 1
# Chapter 8: Operators
# Your Turn â€” 1. Split the bill

bill = 247.50
people = 4
tip_rate = 0.18

total = bill + (bill * tip_rate)
each = total / people

print(f"Total with tip: {total:.2f}")
print(f"Each person owes: {each:.2f}")
