# Python Won't Bite, Part 1
# Chapter 24: Testing Your Code
# 6. Test the Edges, Not the Middle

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


for check in (test_normal_case, test_single_value,
              test_empty_does_not_crash, test_negatives_included):
    check()

print("edge cases covered")


# Expected output:
#   edge cases covered
