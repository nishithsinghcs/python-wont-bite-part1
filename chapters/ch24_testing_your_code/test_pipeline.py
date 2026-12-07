# Python Won't Bite, Part 1
# Chapter 24: Testing Your Code
# Run with:  pytest test_pipeline.py
# Built from the book's examples, without the manual check loop.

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


import pytest


@pytest.fixture
def sample_rows():
    """Three known rows: North totals 40, South totals 30."""
    return [
        {"region": "North", "units": 10, "price": 2.0},
        {"region": "North", "units": 5,  "price": 4.0},
        {"region": "South", "units": 3,  "price": 10.0},
    ]


def test_totals(sample_rows):
    assert revenue_by_region(sample_rows) == {"North": 40.0, "South": 30.0}


def test_north_is_the_bigger_region(sample_rows):
    totals = revenue_by_region(sample_rows)
    assert totals["North"] > totals["South"]
