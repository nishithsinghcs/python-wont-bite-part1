# Python Won't Bite, Part 1
# Chapter 19: Loose Ends That Will Trip You Up
# 4. JSON: the Other Data Format

order = {"id": 3, "total": 10.0}
name = order.get("customer", {}).get("name", "unknown")
print(name)
