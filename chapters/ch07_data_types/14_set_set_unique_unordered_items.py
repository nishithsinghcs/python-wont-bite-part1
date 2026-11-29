# Python Won't Bite, Part 1
# Chapter 7: Data Types
# 8. Set (set) — Unique, Unordered Items

unique_numbers = {1, 2, 3, 3}
print(unique_numbers)            # {1, 2, 3}

emails = ["a@mail.com", "b@mail.com", "a@mail.com"]
unique_emails = set(emails)
print(len(unique_emails))        # 2
