# Python Won't Bite, Part 1
# Chapter 19: Loose Ends That Will Trip You Up
# 3. The statistics Module

import statistics

data = [12, 15, 15, 18, 22, 40]

print("mean   :", round(statistics.mean(data), 2))
print("median :", statistics.median(data))
print("mode   :", statistics.mode(data))
print("stdev  :", round(statistics.stdev(data), 2))


# Expected output:
#   mean   : 20.33
#   median : 16.5
#   mode   : 15
#   stdev  : 10.21
