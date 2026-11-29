# Python Won't Bite, Part 1
# Chapter 16: The Shape of Real Data
# 8. Walking Two Lists Together

names = ["Ana", "Ben", "Cora"]
scores = [88, 92, 79]

for name, score in zip(names, scores):
    print(f"{name:<6} {score}")

paired = dict(zip(names, scores))
print(paired)


# Expected output:
#   Ana    88
#   Ben    92
#   Cora   79
#   {'Ana': 88, 'Ben': 92, 'Cora': 79}
