# Python Won't Bite, Part 1
# Chapter 10: Loops (for and while)
# 7. Nested Loops

for row in range(1, 3):
    for seat in ["A", "B"]:
        print(f"Row {row} Seat {seat}")


# Expected output:
#   Row 1 Seat A
#   Row 1 Seat B
#   Row 2 Seat A
#   Row 2 Seat B
