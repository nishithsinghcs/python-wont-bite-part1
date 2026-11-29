# Python Won't Bite, Part 1
# Chapter 11: Functions
# 5. Default Parameter Values

def add_item(item, cart=None):
    if cart is None:
        cart = []
    cart.append(item)
    return cart
