# Python Won't Bite, Part 1
# Chapter 7: Data Types
# 2. Float (float) — Decimal Numbers

from decimal import Decimal

print(0.1 + 0.2)                            # 0.30000000000000004
print(Decimal("0.1") + Decimal("0.2"))      # 0.3
