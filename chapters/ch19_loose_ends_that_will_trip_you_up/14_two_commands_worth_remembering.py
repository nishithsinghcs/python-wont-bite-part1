# Python Won't Bite, Part 1
# Chapter 19: Loose Ends That Will Trip You Up
# 6. Two Commands Worth Remembering

text = "hello"

print([m for m in dir(text) if not m.startswith("_")][:8])


# Expected output:
#   ['capitalize', 'casefold', 'center', 'count', 'encode', 'endswith', 'expandtabs', 'find']
