# Python Won't Bite, Part 1
# Chapter 4: How Python Works Behind the Scenes
# Step 2: Python Compiles Your Code to Bytecode

import dis

def add_numbers(a, b):
    return a + b

dis.dis(add_numbers)


# verify: version-specific
# Expected output (Python 3.12 - bytecode differs between versions):
#     3           0 RESUME                   0
#
#     4           2 LOAD_FAST                0 (a)
#                 4 LOAD_FAST                1 (b)
#                 6 BINARY_OP                0 (+)
#                10 RETURN_VALUE
