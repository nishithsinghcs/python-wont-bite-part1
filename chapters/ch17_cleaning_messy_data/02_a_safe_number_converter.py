# Python Won't Bite, Part 1
# Chapter 17: Cleaning Messy Data
# 2. A Safe Number Converter

def clean_number(text):
    """Turn a messy numeric string into a float, or None if it cannot be done."""
    text = text.strip().replace(",", "")
    if text == "" or text.lower() in {"n/a", "na", "none", "-"}:
        return None
    try:
        return float(text)
    except ValueError:
        return None


raw_prices = [" 1,200.50 ", "980", "n/a", "", "45.00"]
cleaned = [clean_number(p) for p in raw_prices]

print(cleaned)


# Expected output:
#   [1200.5, 980.0, None, None, 45.0]
