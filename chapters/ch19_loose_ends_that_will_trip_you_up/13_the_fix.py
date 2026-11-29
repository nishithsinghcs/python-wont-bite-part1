# Python Won't Bite, Part 1
# Chapter 19: Loose Ends That Will Trip You Up
# 5. How to Read a Traceback â€” The fix

def clean_number(text):
    text = text.strip().replace(",", "")
    if text == "" or text.lower() in {"n/a", "na", "none", "-"}:
        return None
    try:
        return float(text)
    except ValueError:
        return None


def load_prices(rows):
    values = [clean_number(r["price"]) for r in rows]
    return [v for v in values if v is not None]


def average_price(rows):
    prices = load_prices(rows)
    if not prices:
        return 0.0
    return round(sum(prices) / len(prices), 2)


sales = [{"price": "10.50"}, {"price": "8.00"}, {"price": "n/a"}]
print("average:", average_price(sales))
print("rows used:", len(load_prices(sales)), "of", len(sales))


# Expected output:
#   average: 9.25
#   rows used: 2 of 3
