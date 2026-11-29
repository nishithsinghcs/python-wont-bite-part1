# Python Won't Bite, Part 1
# Chapter 9: Conditional Statements (if / elif / else)
# 3. if / elif / else — Choosing Between Many Paths

score = 85

if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
else:
    grade = "F"

print(f"Your grade is {grade}")


# Expected output:
#   Your grade is B
