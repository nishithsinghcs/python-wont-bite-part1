# Python Won't Bite, Part 1
# Chapter 13: File Handling
# Your Turn â€” 2. Append a log entry safely

with open("run.log", "w") as f:
    f.write("first run\n")

with open("run.log", "a") as f:
    f.write("second run\n")

with open("run.log") as f:
    print(f.read().strip())
