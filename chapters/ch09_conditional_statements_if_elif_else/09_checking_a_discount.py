# Python Won't Bite, Part 1
# Chapter 9: Conditional Statements (if / elif / else)
# 9. Real-Life Scenarios â€” Checking a discount

total = 250
is_member = True

if total > 200 and is_member:
    discount = 0.20
elif total > 200:
    discount = 0.10
else:
    discount = 0

print(f"Discount: {discount * 100:.0f}%")    # Discount: 20%
