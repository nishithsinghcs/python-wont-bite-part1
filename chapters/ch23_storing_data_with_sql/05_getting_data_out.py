# Python Won't Bite, Part 1
# Chapter 23: Storing Data with SQL
# 4. Getting Data Out

import sqlite3
conn = sqlite3.connect(":memory:")
conn.row_factory = sqlite3.Row          # rows behave like dictionaries
cur = conn.cursor()
cur.execute("CREATE TABLE sales (region TEXT, units INTEGER)")
cur.execute("INSERT INTO sales VALUES (?, ?)", ("North", 12))

row = cur.execute("SELECT region, units FROM sales").fetchone()
print(row["region"], row["units"])
print(dict(row))


# Expected output:
#   North 12
#   {'region': 'North', 'units': 12}
