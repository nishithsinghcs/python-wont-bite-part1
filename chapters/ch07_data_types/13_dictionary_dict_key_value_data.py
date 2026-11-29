# Python Won't Bite, Part 1
# Chapter 7: Data Types
# 7. Dictionary (dict) — Key-Value Data

person = {
    "name": "John",
    "age": 30,
    "city": "Dallas"
}

print(person["name"])            # John
print(person.get("country"))     # None - no error if the key is missing
