# Python Won't Bite, Part 1
# Chapter 14: Exception Handling
# Your Turn â€” 2. Handle a missing file gracefully

try:
    with open("settings_that_do_not_exist.conf") as f:
        settings = f.read()
except FileNotFoundError:
    settings = "theme=light"
    print("No settings file found, using defaults.")

print("settings:", settings)
