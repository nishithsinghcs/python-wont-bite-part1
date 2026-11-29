# Python Won't Bite, Part 1
# Chapter 23: Storing Data with SQL
# 5. The SQL You Actually Need â€” Filtering

import sqlite3
conn = sqlite3.connect(":memory:"); cur = conn.cursor()
cur.execute("CREATE TABLE sales (product TEXT, units INTEGER)")
cur.executemany("INSERT INTO sales VALUES (?,?)",
    [("Notebook",12),("Pen",40),("Lamp",3),("Notebook",25),("Pen",60)])

for row in cur.execute(
        "SELECT product, units FROM sales WHERE units > ? ORDER BY units DESC", (20,)):
    print(row)


# Expected output:
#   ('Pen', 60)
#   ('Pen', 40)
#   ('Notebook', 25)
