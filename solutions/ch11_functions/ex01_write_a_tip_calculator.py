# Python Won't Bite, Part 1
# Chapter 11: Functions
# Your Turn â€” 1. Write a tip calculator

def total_with_tip(bill, tip_percent=15):
    """Return the bill plus a tip."""
    return bill + (bill * tip_percent / 100)

print(f"{total_with_tip(80):.2f}")
print(f"{total_with_tip(80, 20):.2f}")
