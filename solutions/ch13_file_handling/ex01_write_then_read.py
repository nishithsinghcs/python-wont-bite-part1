# Python Won't Bite, Part 1
# Chapter 13: File Handling
# Your Turn â€” 1. Write then read

with open("notes.txt", "w") as f:
    f.write("Learn the basics\n")
    f.write("Practise daily\n")
    f.write("Build something real\n")

with open("notes.txt", "r") as f:
    for number, line in enumerate(f, start=1):
        print(number, line.strip())
