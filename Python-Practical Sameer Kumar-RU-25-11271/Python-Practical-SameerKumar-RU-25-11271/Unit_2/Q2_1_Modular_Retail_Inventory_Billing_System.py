# Name        : Sameer Kumar
# Roll Number : RU-25-11271
# Unit        : 2 - Python Collections, Modules & Functions
# Question    : 2.1 - Modular Retail Inventory & Billing System
# Note        : Needs billing_utils.py in the same folder.

import math
import datetime

import billing_utils as bu

# Inventory: nested dictionaries  code -> {name, price, stock, category}
inventory = {
    "G101": {"name": "Rice 1kg", "price": 60.0, "stock": 100, "category": "Grocery"},
    "G102": {"name": "Wheat Flour 5kg", "price": 250.0, "stock": 50, "category": "Grocery"},
    "G103": {"name": "Cooking Oil 1L", "price": 180.0, "stock": 40, "category": "Grocery"},
    "S201": {"name": "Notebook", "price": 40.0, "stock": 200, "category": "Stationery"},
    "S202": {"name": "Gel Pen Pack", "price": 120.0, "stock": 80, "category": "Stationery"},
    "E301": {"name": "USB Cable", "price": 350.0, "stock": 30, "category": "Electronics"},
    "E302": {"name": "Earphones", "price": 1299.0, "stock": 15, "category": "Electronics"},
    "E303": {"name": "Power Bank", "price": 2199.0, "stock": 10, "category": "Electronics"},
    "H401": {"name": "Detergent 1kg", "price": 210.0, "stock": 60, "category": "Household"},
    "H402": {"name": "Hand Wash", "price": 99.0, "stock": 70, "category": "Household"},
}
PROMO_CATEGORIES = {"Stationery", "Household"}  # set of promotional categories
cart = []  # list of cart lines


def show_inventory():
    print(f"\n{'Code':<7}{'Item':<20}{'Category':<13}{'Price':>10}{'Stock':>7}")
    print("-" * 57)
    for code, d in inventory.items():
        print(f"{code:<7}{d['name']:<20}{d['category']:<13}{d['price']:>10.2f}{d['stock']:>7}")


def show_cart():
    if not cart:
        print("\nCart is empty.")
        return
    print(f"\n{'Code':<7}{'Item':<20}{'Qty':>5}{'Price':>10}{'Amount':>12}")
    print("-" * 54)
    for l in cart:
        print(f"{l['code']:<7}{l['name']:<20}{l['qty']:>5}{l['price']:>10.2f}{l['qty'] * l['price']:>12.2f}")
    print("-" * 54)
    print(f"{'Subtotal':<42}{bu.cart_subtotal(cart):>12.2f}")


def checkout():
    if not cart:
        print("\nCart is empty - nothing to bill.")
        return False

    purchased = {l["category"] for l in cart}  # set of unique purchased categories
    promo_hit = purchased & PROMO_CATEGORIES   # intersection with promo set
    no_promo = purchased - PROMO_CATEGORIES    # difference
    promo_amount = sum(l["qty"] * l["price"] for l in cart if l["category"] in promo_hit)

    subtotal = bu.cart_subtotal(cart)
    tier_rate = bu.tier_discount_rate(subtotal)
    tier_disc = subtotal * tier_rate
    promo_disc = promo_amount * bu.PROMO_EXTRA_DISCOUNT
    taxable = subtotal - tier_disc - promo_disc
    gst = bu.calculate_gst(taxable)
    grand = taxable + gst
    rounded = math.ceil(grand)

    now = datetime.datetime.now()
    inv_no = "INV" + now.strftime("%Y%m%d%H%M%S")

    print("\n" + "=" * 54)
    print("               RETAIL INVOICE")
    print("=" * 54)
    print(f"Invoice No : {inv_no}")
    print(f"Date/Time  : {now.strftime('%d-%m-%Y %I:%M:%S %p')}")
    print("-" * 54)
    show_cart()
    print(f"{'Tier discount (' + format(tier_rate * 100, '.0f') + '%)':<42}{-tier_disc:>12.2f}")
    print(f"{'Promo discount (5% on promo categories)':<42}{-promo_disc:>12.2f}")
    print(f"{'Taxable amount':<42}{taxable:>12.2f}")
    print(f"{'GST (18%)':<42}{gst:>12.2f}")
    print(f"{'Round off':<42}{rounded - grand:>12.2f}")
    print("=" * 54)
    print(f"{'GRAND TOTAL':<42}{bu.money(rounded):>12}")
    print("=" * 54)
    print("Categories purchased     :", ", ".join(sorted(purchased)))
    print("Promo categories matched :", ", ".join(sorted(promo_hit)) or "None")
    print("Non-promo categories     :", ", ".join(sorted(no_promo)) or "None")
    print("Thank you for shopping!")

    bu.update_stock(inventory, cart)
    cart.clear()
    return True


def main():
    while True:
        print("\n===== RETAIL BILLING SYSTEM =====")
        print("1. View inventory\n2. Add item to cart\n3. View cart\n4. Checkout & print invoice\n5. Exit")
        choice = input("Choose an option: ").strip()
        if choice == "1":
            show_inventory()
        elif choice == "2":
            code = input("Item code: ").strip()
            try:
                qty = int(input("Quantity : "))
            except ValueError:
                print("Invalid quantity.")
                continue
            ok, msg = bu.add_to_cart(inventory, cart, code, qty)
            print(msg)
        elif choice == "3":
            show_cart()
        elif choice == "4":
            checkout()
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice, try again.")


if __name__ == "__main__":
    main()
