# Python Won't Bite, Part 1
# Chapter 24: Testing Your Code
# Your Turn â€” 1. Test a discount rule

def discount(total):
    if total > 200:
        return 0.20
    if total > 100:
        return 0.10
    return 0.0

def test_high_band():
    assert discount(250) == 0.20

def test_middle_band():
    assert discount(150) == 0.10

def test_no_discount():
    assert discount(50) == 0.0

def test_boundaries_are_exclusive():
    assert discount(200) == 0.10
    assert discount(100) == 0.0

for check in (test_high_band, test_middle_band, test_no_discount,
              test_boundaries_are_exclusive):
    check()
print("all discount tests passed")
