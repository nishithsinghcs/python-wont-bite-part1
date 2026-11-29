# Python Won't Bite, Part 1
# Chapter 23: Storing Data with SQL
# 6. Reading a Query Into Python

import sqlite3

conn = sqlite3.connect(":memory:")
conn.row_factory = sqlite3.Row
cur = conn.cursor()
cur.execute("CREATE TABLE sales (region TEXT, units INTEGER, price REAL)")
cur.executemany("INSERT INTO sales VALUES (?,?,?)",
    [("North",12,4.50),("South",40,1.20),("North",3,24.99)])

rows = [dict(r) for r in cur.execute(
    "SELECT region, SUM(units*price) AS revenue FROM sales GROUP BY region")]

print(rows)


# Expected output:
#   [{'region': 'North', 'revenue': 128.97}, {'region': 'South', 'revenue': 48.0}]
