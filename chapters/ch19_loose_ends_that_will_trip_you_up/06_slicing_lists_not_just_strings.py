# Python Won't Bite, Part 1
# Chapter 19: Loose Ends That Will Trip You Up
# 2. Slicing Lists, Not Just Strings

rows = [{"id": n, "value": n * 10} for n in range(1, 50001)]

print("rows loaded:", len(rows))
for row in rows[:3]:
    print(row)


# Expected output:
#   rows loaded: 50000
#   {'id': 1, 'value': 10}
#   {'id': 2, 'value': 20}
#   {'id': 3, 'value': 30}
