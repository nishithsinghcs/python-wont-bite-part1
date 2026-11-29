# Python Won't Bite, Part 1
# Chapter 19: Loose Ends That Will Trip You Up
# Your Turn â€” 2. Peek at a big dataset

rows = [{"id": n, "amount": n * 1.5} for n in range(1, 1001)]

print("rows:", len(rows))
print("first two:", rows[:2])
print("last one :", rows[-1])
