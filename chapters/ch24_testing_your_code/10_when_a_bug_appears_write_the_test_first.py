# Python Won't Bite, Part 1
# Chapter 24: Testing Your Code
# 9. When a Bug Appears, Write the Test First

def clean_number(text):
    # the fix:
    text = text.strip().replace(",", "").replace("$", "")
    if text == "" or text.lower() in {"n/a", "na", "none", "-"}:
        return None
    try:
        return float(text)
    except ValueError:
        return None


def test_handles_currency_symbol():  # the bug, as a test
    assert clean_number("$1,200.50") == 1200.5


test_handles_currency_symbol()
print("bug fixed, and it cannot come back unnoticed")


# Expected output:
#   bug fixed, and it cannot come back unnoticed
