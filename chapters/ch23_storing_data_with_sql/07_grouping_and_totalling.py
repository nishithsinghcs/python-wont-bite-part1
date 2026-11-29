# Python Won't Bite, Part 1
# Chapter 23: Storing Data with SQL
# 5. The SQL You Actually Need â€” Grouping and totalling

import sqlite3
conn = sqlite3.connect(":memory:"); cur = conn.cursor()
cur.execute("CREATE TABLE sales (region TEXT, units INTEGER, price REAL)")
cur.executemany("INSERT INTO sales VALUES (?,?,?)",
    [("North",12,4.50),("South",40,1.20),("North",3,24.99),
     ("East",25,4.50),("East",60,1.20),("North",15,8.00),("West",2,24.99)])

query = """
    SELECT region,
           COUNT(*)                   AS orders,
           ROUND(SUM(units * price), 2) AS revenue
    FROM sales
    GROUP BY region
    ORDER BY revenue DESC
"""

for region, orders, revenue in cur.execute(query):
    word = "order" if orders == 1 else "orders"
    print(f"{region:<6} {orders:>3} {word:<6}  {revenue:>8.2f}")


# Expected output:
#   North    3 orders    248.97
#   East     2 orders    184.50
#   West     1 order      49.98
#   South    1 order      48.00
