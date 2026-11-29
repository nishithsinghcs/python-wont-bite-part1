# Python Won't Bite, Part 1
# Chapter 19: Loose Ends That Will Trip You Up
# 1. Generator Expressions: the Brackets You Can Leave Out

sales = [{"amount": 120.0}, {"amount": 80.5}]

total = sum(row["amount"] for row in sales)
print(total)


# Expected output:
#   200.5
