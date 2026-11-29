# Python Won't Bite, Part 1
# Chapter 22: Talking to APIs
# 9. Being a Good Citizen

import time

for page in range(1, 4):
    # fetch the page here
    time.sleep(0.2)      # be polite between calls

print("done, politely")


# Expected output:
#   done, politely
