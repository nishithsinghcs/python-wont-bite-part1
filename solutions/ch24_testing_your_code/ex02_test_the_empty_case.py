# Python Won't Bite, Part 1
# Chapter 24: Testing Your Code
# Your Turn â€” 2. Test the empty case

def highest(values):
    if not values:
        return None
    return max(values)

def test_normal():
    assert highest([3, 9, 2]) == 9

def test_empty_returns_none():
    assert highest([]) is None

test_normal()
test_empty_returns_none()
print("empty case handled")
