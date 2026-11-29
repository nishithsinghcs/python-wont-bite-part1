# Python Won't Bite, Part 1
# Chapter 23: Storing Data with SQL
# 4. Getting Data Out

import sqlite3
conn = sqlite3.connect(":memory:"); cur = conn.cursor()
cur.execute("""CREATE TABLE sales (id INTEGER PRIMARY KEY, region TEXT,
               product TEXT, units INTEGER, price REAL, sold_on TEXT)""")
cur.executemany("INSERT INTO sales (region,product,units,price,sold_on) VALUES (?,?,?,?,?)",
    [("North","Notebook",12,4.50,"2026-01-05"), ("South","Pen",40,1.20,"2026-01-18"),
     ("North","Lamp",3,24.99,"2026-01-29")])

for row in cur.execute("SELECT region, product, units FROM sales"):
    print(row)


# Expected output:
#   ('North', 'Notebook', 12)
#   ('South', 'Pen', 40)
#   ('North', 'Lamp', 3)
