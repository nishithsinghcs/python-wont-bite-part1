# Python Won't Bite, Part 1
# Chapter 23: Storing Data with SQL
# 2. Creating a Database

import sqlite3

conn = sqlite3.connect(":memory:")
cur = conn.cursor()

cur.execute("""
    CREATE TABLE sales (
        id      INTEGER PRIMARY KEY,
        region  TEXT,
        product TEXT,
        units   INTEGER,
        price   REAL,
        sold_on TEXT
    )
""")

print("table created")


# Expected output:
#   table created
