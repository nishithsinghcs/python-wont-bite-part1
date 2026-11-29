# Python Won't Bite, Part 1
# Chapter 23: Storing Data with SQL
# 7. Closing Up Properly

import sqlite3

with sqlite3.connect(":memory:") as conn:
    cur = conn.cursor()
    cur.execute("CREATE TABLE t (n INTEGER)")
    cur.executemany("INSERT INTO t VALUES (?)", [(1,), (2,), (3,)])
    print("sum:", cur.execute("SELECT SUM(n) FROM t").fetchone()[0])


# Expected output:
#   sum: 6
