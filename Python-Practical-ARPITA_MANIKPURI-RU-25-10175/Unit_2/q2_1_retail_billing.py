# Name: ARPITA MANIKPURI | ERP/Roll No: RU-25-10175 | Unit: 2 | Question: 2.1
# Modular Retail Inventory & Billing System (driver script)
import math
import datetime
from billing_utils import tiered_discount, apply_gst, format_line

# Nested dictionaries: code -> {name, price, stock, category}
inventory = {
    "P101": {"name": "Rice 5kg",       "price": 450.0,  "stock": 20, "category": "Grocery"},
    "P102": {"name": "Sunflower Oil 1L","price": 160.0, "stock": 35, "category": "Grocery"},
    "P201": {"name": "Wireless Mouse",  "price": 899.0, "stock": 10, "category": "Electronics"},
    "P202": {"name": "USB Cable",       "price": 149.0, "stock": 50, "category": "Electronics"},
    "P301": {"name": "Notebook A4",     "price": 60.0,  "stock": 100, "category": "Stationery"},
}
PROMO_CATEGORIES = {"Electronics", "Stationery"}   # promotional categories

def main():
    cart = []                       # list of (code, qty)
    while True:
        code = input("Item code (blank to checkout): ").strip().upper()
        if not code:
            break
        if code not in inventory:
            print("Unknown code.")
            continue
        qty = int(input("Quantity: "))
        if qty > inventory[code]["stock"]:
            print(f"Only {inventory[code]['stock']} in stock.")
            continue
        cart.append((code, qty))
        inventory[code]["stock"] -= qty

    if not cart:
        print("Cart is empty.")
        return

    purchased_categories = {inventory[c]["category"] for c, _ in cart}   # set of unique categories
    promo_hits = purchased_categories & PROMO_CATEGORIES                  # set intersection
    non_promo = purchased_categories - PROMO_CATEGORIES                   # set difference

    subtotal = sum(inventory[c]["price"] * q for c, q in cart)
    rate = tiered_discount(subtotal)
    discount = round(subtotal * rate, 2)
    taxable = subtotal - discount
    gst = apply_gst(taxable)
    total = round(taxable + gst, 2)

    now = datetime.datetime.now().strftime("%d-%m-%Y %H:%M:%S")
    print("\n" + "=" * 60)
    print(f"{'STORE INVOICE':^60}")
    print(f"Date: {now}")
    print("-" * 60)
    print(f"{'Item':<20}{'Qty':>5}{'Price':>10}{'Amount':>12}")
    for c, q in cart:
        print(format_line(inventory[c]["name"], q, inventory[c]["price"]))
    print("-" * 60)
    print(f"{'Subtotal':<47}{subtotal:>13.2f}")
    print(f"{'Discount (' + str(int(rate * 100)) + '%)':<47}{-discount:>13.2f}")
    print(f"{'GST (18%)':<47}{gst:>13.2f}")
    print(f"{'TOTAL':<47}{total:>13.2f}")
    print("=" * 60)
    print("Categories bought  :", sorted(purchased_categories))
    print("Promo categories   :", sorted(promo_hits) or "None")
    print("Non-promo categories:", sorted(non_promo) or "None")
    print("Loyalty points     :", math.floor(total / 100))

if __name__ == "__main__":
    main()
