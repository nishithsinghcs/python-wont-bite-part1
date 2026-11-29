# Python Won't Bite, Part 1
# Chapter 19: Loose Ends That Will Trip You Up
# Your Turn â€” 5. Read the traceback

def ratio(a, b):
    return a / b

def report(values):
    return ratio(values[0], values[1])

try:
    print(report([10, 0]))
except ZeroDivisionError as e:
    print("Error type :", type(e).__name__)
    print("Message    :", e)
    print("At fault   : the call passed 0 as the divisor")
