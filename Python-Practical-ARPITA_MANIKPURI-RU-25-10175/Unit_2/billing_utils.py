# Name: ARPITA MANIKPURI | ERP/Roll No: RU-25-10175 | Unit: 2 | Question: 2.1
# Helper module: discounts, GST and invoice line formatting
GST_RATE = 0.18

def tiered_discount(amount):
    """Return discount rate based on the subtotal."""
    if amount >= 5000:
        return 0.15
    if amount >= 2000:
        return 0.10
    if amount >= 500:
        return 0.05
    return 0.0

def apply_gst(amount, rate=GST_RATE):
    return round(amount * rate, 2)

def format_line(name, qty, price):
    return f"{name:<20}{qty:>5}{price:>10.2f}{qty * price:>12.2f}"
