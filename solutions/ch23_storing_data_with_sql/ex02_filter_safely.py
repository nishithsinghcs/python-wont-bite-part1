# Python Won't Bite, Part 1
# Chapter 23: Storing Data with SQL
# Your Turn â€” 2. Filter safely

import sqlite3

conn = sqlite3.connect(":memory:")
cur = conn.cursor()
cur.execute("CREATE TABLE expenses (category TEXT, amount REAL)")
cur.executemany("INSERT INTO expenses VALUES (?, ?)",
                [("travel", 240.0), ("food", 55.5), ("travel", 120.0), ("books", 31.0)])

rows = cur.execute(
    "SELECT category, SUM(amount) FROM expenses GROUP BY category HAVING SUM(amount) > ?",
    (100,)).fetchall()
print(rows)
