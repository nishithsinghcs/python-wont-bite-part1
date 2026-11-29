# Python Won't Bite, Part 1
# Chapter 19: Loose Ends That Will Trip You Up
# Your Turn â€” 3. Mean versus median

import statistics

salaries = [38000, 41000, 42000, 44000, 45000, 210000]

print("mean  :", round(statistics.mean(salaries)))
print("median:", round(statistics.median(salaries)))
print("The median is the honest number here - one outlier distorts the mean.")
