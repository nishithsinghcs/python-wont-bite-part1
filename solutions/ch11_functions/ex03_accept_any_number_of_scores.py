# Python Won't Bite, Part 1
# Chapter 11: Functions
# Your Turn â€” 3. Accept any number of scores

def average(*scores):
    """Return the mean of any number of scores."""
    if not scores:
        return 0.0
    return round(sum(scores) / len(scores), 1)

print(average(88, 92, 79))
print(average())
