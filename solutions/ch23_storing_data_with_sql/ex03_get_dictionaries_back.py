# Python Won't Bite, Part 1
# Chapter 23: Storing Data with SQL
# Your Turn â€” 3. Get dictionaries back

import sqlite3

conn = sqlite3.connect(":memory:")
conn.row_factory = sqlite3.Row
cur = conn.cursor()
cur.execute("CREATE TABLE expenses (category TEXT, amount REAL)")
cur.executemany("INSERT INTO expenses VALUES (?, ?)",
                [("travel", 240.0), ("food", 55.5)])

rows = [dict(r) for r in cur.execute(
    "SELECT category, ROUND(SUM(amount),2) AS total FROM expenses GROUP BY category")]
print(rows)
