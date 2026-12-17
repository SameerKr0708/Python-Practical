# Name        : Sameer Kumar
# Roll Number : RU-25-11271
# Unit        : 2 - Python Collections, Modules & Functions
# Question    : 2.1 - Helper module (billing_utils.py) for Modular Retail Inventory & Billing System

GST_RATE = 0.18
PROMO_EXTRA_DISCOUNT = 0.05  # extra discount on promotional categories


def tier_discount_rate(subtotal):
    """Tiered discount based on cart subtotal."""
    if subtotal >= 5000:
        return 0.15
    if subtotal >= 2000:
        return 0.10
    if subtotal >= 1000:
        return 0.05
    return 0.0


def calculate_gst(amount, rate=GST_RATE):
    return amount * rate


def money(value):
    return f"Rs. {value:,.2f}"


def add_to_cart(inventory, cart, code, qty):
    """Validate and add an item to the cart. Returns (success, message)."""
    code = code.upper()
    if code not in inventory:
        return False, f"Item code '{code}' not found."
    if qty <= 0:
        return False, "Quantity must be at least 1."
    item = inventory[code]
    already = sum(c["qty"] for c in cart if c["code"] == code)
    if already + qty > item["stock"]:
        return False, f"Only {item['stock'] - already} unit(s) of {item['name']} available."
    for line in cart:
        if line["code"] == code:
            line["qty"] += qty
            break
    else:
        cart.append({"code": code, "name": item["name"], "qty": qty,
                     "price": item["price"], "category": item["category"]})
    return True, f"Added {qty} x {item['name']} to cart."


def cart_subtotal(cart):
    return sum(line["qty"] * line["price"] for line in cart)


def update_stock(inventory, cart):
    for line in cart:
        inventory[line["code"]]["stock"] -= line["qty"]
