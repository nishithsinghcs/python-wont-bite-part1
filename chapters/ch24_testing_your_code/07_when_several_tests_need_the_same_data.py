# Python Won't Bite, Part 1
# Chapter 24: Testing Your Code
# 7. Testing a Whole Pipeline on Known Numbers â€” When Several Tests Need the Same Data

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
