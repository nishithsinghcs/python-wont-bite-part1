# Python Won't Bite, Part 1
# Chapter 9: Conditional Statements (if / elif / else)
# Your Turn â€” 2. Decide on the shipping cost

order_total = 32.00
is_member = True

if order_total > 50 or is_member:
    shipping = 0.00
else:
    shipping = 5.99

print(f"Shipping: {shipping:.2f}")
