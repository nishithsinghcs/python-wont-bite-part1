# Python Won't Bite, Part 1
# Chapter 27: The File From Hell — the Capstone
# Capstone: the file from hell -> honest quality report

# ======================================================================
# Step 1: Behold
# ======================================================================
import csv

MESSY = [
    ["order_id","customer","region","product","qty","price","order_date"],
    ["1001"," Ana Rao ","north","Notebook","12","$4.50","2026-01-05"],
    ["1002","Ben Ortiz","SOUTH","Pen","40","1.20","05/01/2026"],
    ["1003","cora lin","North","Lamp","3","$24.99","Jan 29, 2026"],
    ["1004","Dev Patel"," east ","Notebook","25","4.50","2026-02-02"],
    ["1005","Eve Novak","South","Mug","n/a","8.00","2026-02-14"],
    ["1004","Dev Patel","east","Notebook","25","4.50","2026-02-02"],
    ["1006","Fay Burke","East","Pen","60","1.20","2026-02-21"],
    ["1007","Gus Hall","north","Mug","-15","8.00","2026-03-03"],
    ["1008","Hana Kim","West","Lamp","2","24.99","11/03/2026"],
    ["1009","","East","Notebook","18","4,500.00","2026-03-19"],
    ["1010","Ivan Cruz","NORTH","Pen","","1.20","2026-03-27"],
    ["1011","Jo Mensah","south","Desk","1","NULL","Mar 30, 2026"],
]

with open("messy_sales.csv", "w", newline="") as f:
    csv.writer(f).writerows(MESSY)

print(f"Wrote messy_sales.csv: {len(MESSY) - 1} rows, and almost all of them have something wrong.")


# ======================================================================
# Step 2: Read It
# ======================================================================
import csv

with open("messy_sales.csv", newline="") as f:
    raw_rows = list(csv.DictReader(f))

print("rows read:", len(raw_rows))
print()
print("A quick look at what we are dealing with:")
for row in raw_rows[:3]:
    print(" ", row)


# ======================================================================
# Step 3: Three Small Cleaners
# ======================================================================
from datetime import datetime

DATE_FORMATS = ["%Y-%m-%d", "%d/%m/%Y", "%b %d, %Y"]
MISSING = {"", "n/a", "na", "null", "none", "-"}


def clean_text(value):
    """Trim and normalise a text field; empty becomes None."""
    value = (value or "").strip()
    return None if value.lower() in MISSING else value


def clean_number(value):
    """Strip currency symbols and separators; return a float or None."""
    text = (value or "").strip().replace(",", "").replace("$", "")
    if text.lower() in MISSING:
        return None
    try:
        return float(text)
    except ValueError:
        return None


def clean_date(value):
    """Try each known date format in turn; return ISO text or None."""
    text = (value or "").strip()
    if text.lower() in MISSING:
        return None
    for fmt in DATE_FORMATS:
        try:
            return datetime.strptime(text, fmt).strftime("%Y-%m-%d")
        except ValueError:
            continue
    return None


print(clean_number("$4.50"), clean_number("4,500.00"), clean_number("NULL"))
print(clean_date("2026-01-05"), clean_date("05/01/2026"), clean_date("Jan 29, 2026"))
print(repr(clean_text("  Ana Rao  ")), clean_text(""))


# ======================================================================
# Step 4: Clean, and Count What You Reject
# ======================================================================
problems = {
    "missing_field": 0, "duplicate": 0, "bad_date": 0, "bad_qty": 0,
    "bad_price": 0, "negative_qty": 0, "fractional_qty": 0, "no_customer": 0,
}
seen_ids = set()
warned_ids = set()
clean_rows = []

for row in raw_rows:
    order_id = clean_text(row["order_id"])
    region = clean_text(row["region"])
    product = clean_text(row["product"])

    # An order with no id, no region or no product cannot be chased up,
    # grouped or counted. Unlike a missing customer name, there is no
    # sensible placeholder for these - the row has to go.
    if not (order_id and region and product):
        problems["missing_field"] += 1
        continue

    qty = clean_number(row["qty"])
    price = clean_number(row["price"])
    date = clean_date(row["order_date"])
    customer = clean_text(row["customer"])

    if qty is None:
        problems["bad_qty"] += 1
        continue
    if price is None:
        problems["bad_price"] += 1
        continue
    if date is None:
        problems["bad_date"] += 1
        continue
    if qty < 0:
        problems["negative_qty"] += 1
        continue
    if qty != int(qty):
        problems["fractional_qty"] += 1
        continue
    if customer is None:
        problems["no_customer"] += 1
        warned_ids.add(order_id)
        customer = "(unknown)"

    # Only now, once we know the row is usable, does it claim its id.
    # Checking earlier would let a broken row reserve the id and get a
    # later, valid copy of the same order thrown away as a duplicate.
    if order_id in seen_ids:
        problems["duplicate"] += 1
        continue
    seen_ids.add(order_id)

    clean_rows.append({
        "order_id": order_id,
        "customer": customer,
        "region": region.title(),
        "product": product,
        "qty": int(qty),      # safe: rejected above unless already whole
        "price": price,
        "revenue": round(qty * price, 2),
        "order_date": date,
        "month": date[:7],
    })

print(f"kept    : {len(clean_rows)} of {len(raw_rows)}")
print("rejected:", {k: v for k, v in problems.items() if v})


# ======================================================================
# Step 5: The Step Everyone Skips
# ======================================================================
values = sorted(r["revenue"] for r in clean_rows)
mid = len(values) // 2
median = values[mid] if len(values) % 2 else (values[mid - 1] + values[mid]) / 2

suspects = [r for r in clean_rows if r["revenue"] > median * 10]

print(f"median line value : {median:.2f}")
if suspects:
    print("possible outliers, worth a human eye:")
    for r in suspects:
        print(f"  order {r['order_id']}  {r['product']}  {r['revenue']:,.2f}")
else:
    print("no obvious outliers")


# ======================================================================
# Step 6: Report Honestly
# ======================================================================
from collections import defaultdict, Counter

total_rows = len(raw_rows)
kept = len(clean_rows)
quality = round(kept / total_rows * 100)

# A row that was kept but flagged is not the same as a row that was
# rejected, and neither is the same as a row that sailed through. The
# report has to be able to say which is which.
REJECTED = ("missing_field", "duplicate", "bad_qty", "bad_price",
            "bad_date", "negative_qty", "fractional_qty")
WARNED = ("no_customer",)

flagged_ids = {r["order_id"] for r in suspects}
provisional = sum(r["revenue"] for r in clean_rows)
validated = sum(r["revenue"] for r in clean_rows
                if r["order_id"] not in flagged_ids)

by_region = defaultdict(float)
for r in clean_rows:
    by_region[r["region"]] += r["revenue"]
products = Counter(r["product"] for r in clean_rows)

labels = {"missing_field": "Required field blank", "duplicate": "Duplicate order id",
          "bad_qty": "Quantity unreadable",
          "bad_price": "Price unreadable", "bad_date": "Date unreadable",
          "negative_qty": "Negative quantity", "fractional_qty": "Fractional quantity",
          "no_customer": "Customer name missing"}

lines = []
lines.append("DATA QUALITY AND SALES REPORT")
lines.append("=" * 54)
# A row can be both warned and quarantined - order 1009 is exactly that -
# so these are overlapping subsets of the usable rows, not a partition.
# Reporting them as if they added up would be its own small lie.
warned = len(warned_ids)
quarantined = len(flagged_ids)

lines.append(f"Status           : {'REQUIRES REVIEW' if suspects else 'OK'}")
lines.append(f"Rows in file     : {total_rows}")
lines.append(f"Rows rejected    : {total_rows - kept}")
lines.append(f"Rows usable      : {kept}")
lines.append(f"  carrying a warning : {warned}   counted in both totals")
lines.append(f"  quarantined        : {quarantined}   counted in the provisional total only")
lines.append(f"Usable share     : {quality}%")
lines.append("")

lines.append("Rejected - excluded from every total below")
lines.append("-" * 54)
for key in REJECTED:
    if problems[key]:
        lines.append(f"  {labels[key]:<24} {problems[key]}")
lines.append("")

if any(problems[k] for k in WARNED):
    lines.append("Kept, with a warning - included in the totals")
    lines.append("-" * 54)
    for key in WARNED:
        if problems[key]:
            lines.append(f"  {labels[key]:<24} {problems[key]}  (name filled in)")
    lines.append("")

lines.append("Revenue by region (provisional)")
lines.append("-" * 54)
for region, amount in sorted(by_region.items(), key=lambda kv: kv[1], reverse=True):
    lines.append(f"  {region:<8} {amount:>9,.2f}   {amount / provisional * 100:5.1f}%")
lines.append("")

lines.append(f"Revenue, provisional : {provisional:>12,.2f}  includes flagged rows")
lines.append(f"Revenue, validated   : {validated:>12,.2f}  flagged rows removed")
lines.append(f"Distinct products    : {len(products)}")
if suspects:
    lines.append("")
    lines.append("FLAGGED FOR REVIEW - not in the validated total")
    lines.append("-" * 54)
    for r in suspects:
        lines.append(f"  order {r['order_id']} is {r['revenue'] / median:,.0f}x the median line value")

report = "\n".join(lines)
with open("quality_report.txt", "w") as f:
    f.write(report + "\n")

print(report)


# Expected output:
#   Wrote messy_sales.csv: 12 rows, and almost all of them have something wrong.
#   rows read: 12
#
#   A quick look at what we are dealing with:
#     {'order_id': '1001', 'customer': ' Ana Rao ', 'region': 'north', 'product': 'Notebook', 'qty': '12', 'price': '$4.50', 'order_date': '2026-01-05'}
#     {'order_id': '1002', 'customer': 'Ben Ortiz', 'region': 'SOUTH', 'product': 'Pen', 'qty': '40', 'price': '1.20', 'order_date': '05/01/2026'}
#     {'order_id': '1003', 'customer': 'cora lin', 'region': 'North', 'product': 'Lamp', 'qty': '3', 'price': '$24.99', 'order_date': 'Jan 29, 2026'}
#   4.5 4500.0 None
#   2026-01-05 2026-01-05 2026-01-29
#   'Ana Rao' None
#   kept    : 7 of 12
#   rejected: {'duplicate': 1, 'bad_qty': 2, 'bad_price': 1, 'negative_qty': 1, 'no_customer': 1}
#   median line value : 72.00
#   possible outliers, worth a human eye:
#     order 1009  Notebook  81,000.00
#   DATA QUALITY AND SALES REPORT
#   ======================================================
#   Status           : REQUIRES REVIEW
#   Rows in file     : 12
#   Rows rejected    : 5
#   Rows usable      : 7
#     carrying a warning : 1   counted in both totals
#     quarantined        : 1   counted in the provisional total only
#   Usable share     : 58%
#
#   Rejected - excluded from every total below
#   ------------------------------------------------------
#     Duplicate order id       1
#     Quantity unreadable      2
#     Price unreadable         1
#     Negative quantity        1
#
#   Kept, with a warning - included in the totals
#   ------------------------------------------------------
#     Customer name missing    1  (name filled in)
#
#   Revenue by region (provisional)
#   ------------------------------------------------------
#     East     81,184.50    99.7%
#     North       128.97     0.2%
#     West         49.98     0.1%
#     South        48.00     0.1%
#
#   Revenue, provisional :    81,411.45  includes flagged rows
#   Revenue, validated   :       411.45  flagged rows removed
#   Distinct products    : 3
#
#   FLAGGED FOR REVIEW - not in the validated total
#   ------------------------------------------------------
#     order 1009 is 1,125x the median line value
