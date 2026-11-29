# Python Won't Bite, Part 1
# Chapter 10: Loops (for and while)
# 6. break and continue

for n in range(10):
    if n % 2 == 0:
        continue
    print(n)         # prints only odd numbers
