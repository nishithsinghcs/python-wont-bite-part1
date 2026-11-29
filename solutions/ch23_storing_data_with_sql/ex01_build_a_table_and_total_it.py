# Python Won't Bite, Part 1
# Chapter 23: Storing Data with SQL
# Your Turn â€” 1. Build a table and total it

import sqlite3

conn = sqlite3.connect(":memory:")
cur = conn.cursor()
cur.execute("CREATE TABLE expenses (category TEXT, amount REAL)")
cur.executemany("INSERT INTO expenses VALUES (?, ?)",
                [("travel", 240.0), ("food", 55.5), ("travel", 120.0), ("books", 31.0)])

for category, total in cur.execute(
        "SELECT category, ROUND(SUM(amount),2) FROM expenses "
        "GROUP BY category ORDER BY SUM(amount) DESC"):
    print(f"{category:<8} {total:>8.2f}")
