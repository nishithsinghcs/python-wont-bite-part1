# Python Won't Bite, Part 1
# Chapter 4: How Python Works Behind the Scenes
# Your Turn — 1. Look at real bytecode

import dis

def multiply(a, b):
    return a * b

dis.dis(multiply)
