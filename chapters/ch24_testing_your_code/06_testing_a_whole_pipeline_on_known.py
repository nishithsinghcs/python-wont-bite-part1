# Python Won't Bite, Part 1
# Chapter 24: Testing Your Code
# 7. Testing a Whole Pipeline on Known Numbers

from collections import defaultdict


def revenue_by_region(rows):
    """Total revenue per region, ignoring rows with missing numbers."""
    totals = defaultdict(float)
    for row in rows:
        if row["units"] is None or row["price"] is None:
            continue
        totals[row["region"]] += row["units"] * row["price"]
    return dict(totals)


def test_known_answer():
    # by hand: North is 10x2 + 5x4 = 40, South is 3x10 = 30
    rows = [
        {"region": "North", "units": 10, "price": 2.0},
        {"region": "North", "units": 5,  "price": 4.0},
        {"region": "South", "units": 3,  "price": 10.0},
    ]
    assert revenue_by_region(rows) == {"North": 40.0, "South": 30.0}


def test_skips_broken_rows():
    rows = [
        {"region": "North", "units": 10,   "price": 2.0},
        {"region": "North", "units": None, "price": 2.0},
    ]
    assert revenue_by_region(rows) == {"North": 20.0}


def test_no_rows_gives_nothing():
    assert revenue_by_region([]) == {}


for check in (test_known_answer, test_skips_broken_rows, test_no_rows_gives_nothing):
    check()

print("pipeline verified against hand-checked numbers")


# Expected output:
#   pipeline verified against hand-checked numbers
