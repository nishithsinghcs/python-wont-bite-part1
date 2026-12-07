# Python Won't Bite, Part 1
# Chapter 24: Testing Your Code
# 3. Turning Checks Into Test Functions

def clean_number(text):
    """Turn a messy numeric string into a float, or None if it cannot be done."""
    text = text.strip().replace(",", "")
    if text == "" or text.lower() in {"n/a", "na", "none", "-"}:
        return None
    try:
        return float(text)
    except ValueError:
        return None


def test_plain_number():
    assert clean_number("980") == 980.0

def test_strips_commas_and_spaces():
    assert clean_number(" 1,200.50 ") == 1200.5

def test_missing_becomes_none():
    assert clean_number("n/a") is None
    assert clean_number("") is None

def test_rubbish_becomes_none():
    assert clean_number("free") is None


for check in (test_plain_number, test_strips_commas_and_spaces,
              test_missing_becomes_none, test_rubbish_becomes_none):
    check()

print("4 tests passed")


# Expected output:
#   4 tests passed
