# Python Won't Bite, Part 1
# Chapter 14: Exception Handling
# 5. The finally Block — It Always Runs

try:
    f = open("data.txt", "r")
    print(f.read())
    f.close()
except FileNotFoundError:
    print("File not found!")
finally:
    print("Done attempting to read the file.")
