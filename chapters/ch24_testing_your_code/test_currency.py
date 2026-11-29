# Python Won't Bite, Part 1
# Chapter 24: Testing Your Code
# Run with:  pytest test_currency.py
# Built from the book's examples, without the manual check loop.

def clean_number(text):
    text = text.strip().replace(",", "").replace("$", "")   # the fix
    if text == "" or text.lower() in {"n/a", "na", "-"}:
        return None
    try:
        return float(text)
    except ValueError:
        return None


def test_handles_currency_symbol():      # the bug report, as a test
    assert clean_number("$1,200.50") == 1200.5
