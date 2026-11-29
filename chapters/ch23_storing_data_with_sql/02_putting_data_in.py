# Python Won't Bite, Part 1
# Chapter 23: Storing Data with SQL
# 3. Putting Data In

import sqlite3

conn = sqlite3.connect(":memory:")
cur = conn.cursor()
cur.execute("""CREATE TABLE sales (id INTEGER PRIMARY KEY, region TEXT,
               product TEXT, units INTEGER, price REAL, sold_on TEXT)""")

rows = [
    ("North", "Notebook", 12, 4.50,  "2026-01-05"),
    ("South", "Pen",      40, 1.20,  "2026-01-18"),
    ("North", "Lamp",      3, 24.99, "2026-01-29"),
    ("East",  "Notebook", 25, 4.50,  "2026-02-02"),
    ("East",  "Pen",      60, 1.20,  "2026-02-21"),
    ("North", "Mug",      15, 8.00,  "2026-03-03"),
    ("West",  "Lamp",      2, 24.99, "2026-03-11"),
]

cur.executemany(
    "INSERT INTO sales (region, product, units, price, sold_on) VALUES (?, ?, ?, ?, ?)",
    rows)
conn.commit()

print("rows inserted:", cur.rowcount)


# Expected output:
#   rows inserted: 7
