# Python Won't Bite, Part 1
# Chapter 18: Project — Your First Data Analysis
# Project: messy sales CSV -> cleaned data -> report

# ======================================================================
# Step 1: Create the Data File
# ======================================================================
import csv

RAW_ROWS = [
    ["date", "region", "product", "units", "unit_price"],
    ["2026-01-05", "North", "Notebook", "12", "4.50"],
    ["2026-01-18", "south", "Pen", "40", "1.20"],
    ["2026-01-29", "North", "Lamp", "3", "24.99"],
    ["2026-02-02", "East", "Notebook", "25", "4.50"],
    ["2026-02-14", "SOUTH", "Mug", "n/a", "8.00"],
    ["2026-02-21", "East", "Pen", "60", "1.20"],
    ["2026-03-03", "North", "Mug", "15", "8.00"],
    ["2026-03-11", "West", "Lamp", "2", "24.99"],
    ["2026-03-19", "east", "Notebook", "18", " 4.50 "],
    ["2026-03-27", "North", "Pen", "", "1.20"],
]

with open("sales.csv", "w", newline="") as f:
    csv.writer(f).writerows(RAW_ROWS)

print("Created sales.csv with", len(RAW_ROWS) - 1, "rows of sales data.")


# ======================================================================
# Step 2: Load It
# ======================================================================
import csv

with open("sales.csv", newline="") as f:
    reader = csv.DictReader(f)
    rows = list(reader)

print("Loaded", len(rows), "rows.")
print("Columns:", list(rows[0].keys()))
print("First row:", rows[0])


# ======================================================================
# Step 3: Clean It
# ======================================================================
def clean_number(text):
    """Turn a messy numeric string into a float, or return None if it cannot be done."""
    text = text.strip().replace(",", "")
    if text == "" or text.lower() in {"n/a", "na", "none", "-"}:
        return None
    try:
        return float(text)
    except ValueError:
        return None


clean_rows = []
skipped = 0

for row in rows:
    units = clean_number(row["units"])
    price = clean_number(row["unit_price"])

    if units is None or price is None:
        skipped += 1
        continue

    clean_rows.append({
        "date": row["date"].strip(),
        "month": row["date"].strip()[:7],
        "region": row["region"].strip().title(),
        "product": row["product"].strip(),
        "units": int(units),
        "revenue": round(units * price, 2),
    })

print(f"Kept {len(clean_rows)} rows, skipped {skipped} with unusable numbers.")
print("Example cleaned row:", clean_rows[0])


# ======================================================================
# Step 4: Ask Your Questions
# ======================================================================
from collections import defaultdict, Counter

total_revenue = sum(row["revenue"] for row in clean_rows)
total_units = sum(row["units"] for row in clean_rows)

revenue_by_month = defaultdict(float)
revenue_by_region = defaultdict(float)
units_by_product = Counter()

for row in clean_rows:
    revenue_by_month[row["month"]] += row["revenue"]
    revenue_by_region[row["region"]] += row["revenue"]
    units_by_product[row["product"]] += row["units"]

best_month = max(revenue_by_month, key=revenue_by_month.get)

print(f"Total revenue : {total_revenue:,.2f}")
print(f"Total units   : {total_units}")
print(f"Best month    : {best_month} ({revenue_by_month[best_month]:,.2f})")


# ======================================================================
# Step 5: Write the Report
# ======================================================================
lines = []
lines.append("SALES REPORT")
lines.append("=" * 46)
lines.append(f"Rows analysed : {len(clean_rows)}")
lines.append(f"Total revenue : {total_revenue:>12,.2f}")
lines.append(f"Total units   : {total_units:>12,}")
lines.append("")

lines.append("Revenue by month")
lines.append("-" * 46)
for month in sorted(revenue_by_month):
    amount = revenue_by_month[month]
    bar = "#" * int(amount / 20)
    lines.append(f"  {month}  {amount:>10,.2f}  {bar}")
lines.append("")

lines.append("Revenue by region")
lines.append("-" * 46)
for region, amount in sorted(revenue_by_region.items(), key=lambda kv: kv[1], reverse=True):
    share = amount / total_revenue * 100
    lines.append(f"  {region:<8} {amount:>10,.2f}   {share:5.1f}%")
lines.append("")

lines.append("Units sold by product")
lines.append("-" * 46)
for product, units in units_by_product.most_common():
    lines.append(f"  {product:<10} {units:>5}")

report = "\n".join(lines)

with open("sales_report.txt", "w") as f:
    f.write(report + "\n")

print(report)


# Expected output:
#   Created sales.csv with 10 rows of sales data.
#   Loaded 10 rows.
#   Columns: ['date', 'region', 'product', 'units', 'unit_price']
#   First row: {'date': '2026-01-05', 'region': 'North', 'product': 'Notebook', 'units': '12', 'unit_price': '4.50'}
#   Kept 8 rows, skipped 2 with unusable numbers.
#   Example cleaned row: {'date': '2026-01-05', 'month': '2026-01', 'region': 'North', 'product': 'Notebook', 'units': 12, 'revenue': 54.0}
#   Total revenue : 612.45
#   Total units   : 175
#   Best month    : 2026-03 (250.98)
#   SALES REPORT
#   ==============================================
#   Rows analysed : 8
#   Total revenue :       612.45
#   Total units   :          175
#
#   Revenue by month
#   ----------------------------------------------
#     2026-01      176.97  ########
#     2026-02      184.50  #########
#     2026-03      250.98  ############
#
#   Revenue by region
#   ----------------------------------------------
#     East         265.50    43.4%
#     North        248.97    40.7%
#     West          49.98     8.2%
#     South         48.00     7.8%
#
#   Units sold by product
#   ----------------------------------------------
#     Pen          100
#     Notebook      55
#     Mug           15
#     Lamp           5
