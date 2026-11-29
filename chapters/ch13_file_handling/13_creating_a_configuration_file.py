# Python Won't Bite, Part 1
# Chapter 13: File Handling
# 10. Real-Life Scenarios â€” Creating a configuration file

config = "theme=dark\nlanguage=en"

with open("settings.conf", "w") as f:
    f.write(config)
