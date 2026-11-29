# Python Won't Bite, Part 1
# Chapter 26: From API to Database
# Project: saved API response -> SQLite -> SQL report

# ======================================================================
# Step 1: The Saved Response
# ======================================================================
API_RESPONSE = """
{
  "status": "ok",
  "page": 1,
  "total_pages": 1,
  "results": [
    {"id": 101, "placed_on": "2026-02-03T09:14:00Z", "status": "shipped",
     "customer": {"name": "Ana Rao", "country": "IN"},
     "items": [{"sku": "NB-01", "qty": 2, "unit_price": 4.50},
               {"sku": "PN-07", "qty": 10, "unit_price": 1.20}]},
    {"id": 102, "placed_on": "2026-02-05T16:40:00Z", "status": "shipped",
     "customer": {"name": "Ben Ortiz", "country": "US"},
     "items": [{"sku": "LP-22", "qty": 1, "unit_price": 24.99}]},
    {"id": 103, "placed_on": "2026-02-11T11:05:00Z", "status": "cancelled",
     "customer": {"name": "Cora Lin", "country": "US"},
     "items": [{"sku": "MG-03", "qty": 4, "unit_price": 8.00}]},
    {"id": 104, "placed_on": "2026-03-02T08:22:00Z", "status": "shipped",
     "customer": {"name": "Dev Patel", "country": "IN"},
     "items": [{"sku": "NB-01", "qty": 5, "unit_price": 4.50},
               {"sku": "MG-03", "qty": 2, "unit_price": 8.00}]},
    {"id": 105, "placed_on": "2026-03-09T13:51:00Z", "status": "shipped",
     "customer": {"name": "Eve Novak", "country": "DE"},
     "items": [{"sku": "LP-22", "qty": 3, "unit_price": 24.99}]}
  ]
}
"""

with open("orders.json", "w") as f:
    f.write(API_RESPONSE)

print("Saved the API response to orders.json")


# ======================================================================
# Step 2: Load and Check
# ======================================================================
import json

with open("orders.json") as f:
    payload = json.load(f)

if payload.get("status") != "ok":
    raise SystemExit("The API reported a problem; stopping.")

orders = payload["results"]
print("orders returned :", len(orders))
print("pages           :", payload["total_pages"])
print("first customer  :", orders[0]["customer"]["name"])
print("first order has :", len(orders[0]["items"]), "line items")


# ======================================================================
# Step 3: Flatten the Nest
# ======================================================================
from datetime import datetime

flat = []
skipped = 0

for order in orders:
    if order.get("status") != "shipped":
        skipped += 1
        continue

    customer = order.get("customer", {})
    placed = datetime.strptime(order["placed_on"], "%Y-%m-%dT%H:%M:%SZ")

    for item in order.get("items", []):
        flat.append({
            "order_id": order["id"],
            "placed_on": placed.strftime("%Y-%m-%d"),
            "month": placed.strftime("%Y-%m"),
            "customer": customer.get("name", "unknown"),
            "country": customer.get("country", "??"),
            "sku": item["sku"],
            "qty": int(item["qty"]),
            "line_total": round(item["qty"] * item["unit_price"], 2),
        })

print(f"Flattened to {len(flat)} line items from {len(orders) - skipped} shipped orders.")
print(f"Skipped {skipped} order(s) that were not shipped.")
print("Example row:", flat[0])


# ======================================================================
# Step 4: Into the Database
# ======================================================================
import sqlite3

conn = sqlite3.connect("orders.db")
conn.row_factory = sqlite3.Row
cur = conn.cursor()

cur.execute("DROP TABLE IF EXISTS line_items")
cur.execute("""
    CREATE TABLE line_items (
        id         INTEGER PRIMARY KEY,
        order_id   INTEGER,
        placed_on  TEXT,
        month      TEXT,
        customer   TEXT,
        country    TEXT,
        sku        TEXT,
        qty        INTEGER,
        line_total REAL
    )
""")

cur.executemany("""
    INSERT INTO line_items
        (order_id, placed_on, month, customer, country, sku, qty, line_total)
    VALUES (:order_id, :placed_on, :month, :customer, :country, :sku, :qty, :line_total)
""", flat)
conn.commit()

print("rows in database:", cur.execute("SELECT COUNT(*) FROM line_items").fetchone()[0])


# ======================================================================
# Step 5: Ask SQL, Not Python
# ======================================================================
revenue = cur.execute("SELECT ROUND(SUM(line_total), 2) FROM line_items").fetchone()[0]

by_country = cur.execute("""
    SELECT country,
           COUNT(DISTINCT order_id)  AS orders,
           ROUND(SUM(line_total), 2) AS revenue
    FROM line_items
    GROUP BY country
    ORDER BY revenue DESC
""").fetchall()

by_month = cur.execute("""
    SELECT month, ROUND(SUM(line_total), 2) AS revenue
    FROM line_items GROUP BY month ORDER BY month
""").fetchall()

top_sku = cur.execute("""
    SELECT sku, SUM(qty) AS units, ROUND(SUM(line_total), 2) AS revenue
    FROM line_items GROUP BY sku ORDER BY revenue DESC LIMIT 3
""").fetchall()

lines = []
lines.append("ORDERS REPORT")
lines.append("=" * 50)
lines.append(f"Shipped revenue : {revenue:>10,.2f}")
lines.append(f"Line items      : {len(flat):>10}")
lines.append("")

lines.append("By country")
lines.append("-" * 50)
for r in by_country:
    share = r["revenue"] / revenue * 100
    word = "order" if r["orders"] == 1 else "orders"
    lines.append(f"  {r['country']}  {r['orders']} {word:<6}  {r['revenue']:>8.2f}   {share:5.1f}%")
lines.append("")

lines.append("By month")
lines.append("-" * 50)
for r in by_month:
    lines.append(f"  {r['month']}  {r['revenue']:>8.2f}  {'#' * int(r['revenue'] / 5)}")
lines.append("")

lines.append("Top products")
lines.append("-" * 50)
for r in top_sku:
    lines.append(f"  {r['sku']:<7} {r['units']:>3} units  {r['revenue']:>8.2f}")

report = "\n".join(lines)
with open("orders_report.txt", "w") as f:
    f.write(report + "\n")

conn.close()
print(report)


# Expected output:
#   Saved the API response to orders.json
#   orders returned : 5
#   pages           : 1
#   first customer  : Ana Rao
#   first order has : 2 line items
#   Flattened to 6 line items from 4 shipped orders.
#   Skipped 1 order(s) that were not shipped.
#   Example row: {'order_id': 101, 'placed_on': '2026-02-03', 'month': '2026-02', 'customer': 'Ana Rao', 'country': 'IN', 'sku': 'NB-01', 'qty': 2, 'line_total': 9.0}
#   rows in database: 6
#   ORDERS REPORT
#   ==================================================
#   Shipped revenue :     159.46
#   Line items      :          6
#
#   By country
#   --------------------------------------------------
#     DE  1 order      74.97    47.0%
#     IN  2 orders     59.50    37.3%
#     US  1 order      24.99    15.7%
#
#   By month
#   --------------------------------------------------
#     2026-02     45.99  #########
#     2026-03    113.47  ######################
#
#   Top products
#   --------------------------------------------------
#     LP-22     4 units     99.96
#     NB-01     7 units     31.50
#     MG-03     2 units     16.00
