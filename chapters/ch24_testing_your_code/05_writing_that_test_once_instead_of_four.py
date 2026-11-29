# Python Won't Bite, Part 1
# Chapter 24: Testing Your Code
# 6. Test the Edges, Not the Middle â€” Writing That Test Once Instead of Four Times

import pytest


@pytest.mark.parametrize("values, expected", [
    ([10, 20, 30], 20.0),      # the normal case
    ([7],           7.0),      # a single value
    ([],            0.0),      # empty must not crash
    ([-10, 10],     0.0),      # negatives included
])
def test_average(values, expected):
    assert average(values) == expected
