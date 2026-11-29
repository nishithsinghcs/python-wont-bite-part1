# Python Won't Bite, Part 1
# Chapter 24: Testing Your Code
# Run with:  pytest test_average.py
# Built from the book's examples, without the manual check loop.

def average(values):
    """Mean of a list of numbers; 0.0 for an empty list."""
    if not values:
        return 0.0
    return sum(values) / len(values)


def test_normal_case():
    assert average([10, 20, 30]) == 20.0

def test_single_value():
    assert average([7]) == 7.0

def test_empty_does_not_crash():
    assert average([]) == 0.0

def test_negatives_included():
    assert average([-10, 10]) == 0.0


import pytest


@pytest.mark.parametrize("values, expected", [
    ([10, 20, 30], 20.0),      # the normal case
    ([7],           7.0),      # a single value
    ([],            0.0),      # empty must not crash
    ([-10, 10],     0.0),      # negatives included
])
def test_average(values, expected):
    assert average(values) == expected
