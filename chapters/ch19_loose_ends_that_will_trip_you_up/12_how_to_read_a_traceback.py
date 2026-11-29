# Python Won't Bite, Part 1
# Chapter 19: Loose Ends That Will Trip You Up
# 5. How to Read a Traceback

def load_prices(rows):
    return [float(r["price"]) for r in rows]

def average_price(rows):
    prices = load_prices(rows)
    return sum(prices) / len(prices)

sales = [{"price": "10.50"}, {"price": "8.00"}, {"price": "n/a"}]
print(average_price(sales))


# Expected output:
#   Traceback (most recent call last):
#     File "/home/you/report.py", line 9, in <module>
#       print(average_price(sales))
#             ^^^^^^^^^^^^^^^^^^^^
#     File "/home/you/report.py", line 5, in average_price
#       prices = load_prices(rows)
#     File "/home/you/report.py", line 2, in load_prices
#       return [float(r["price"]) for r in rows]
#               ^^^^^^^^^^^^^^^^^
#   ValueError: could not convert string to float: 'n/a'
