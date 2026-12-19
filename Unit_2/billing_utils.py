"""
Name: Leeja Sahu
Roll Number: Ru-25-10749
Unit: Unit 2
Question: 2.1 - Billing Utils Helper Module
"""
import math
from datetime import datetime

GST_RATE = 0.18

def calculate_totals(cart, inventory, promo_codes):
    subtotal = 0.0
    categories = set()
    lines = []
    for code, qty in cart:
        item = inventory[code]
        line_total = item["price"] * qty
        subtotal += line_total
        categories.add(item["category"])
        lines.append((code, item["name"], item["category"], qty, item["price"], line_total))
    discount = subtotal * 0.10 if subtotal >= 1000 else (subtotal * 0.05 if subtotal >= 500 else 0.0)
    taxable = subtotal - discount
    gst = round(taxable * GST_RATE, 2)
    grand_total = round(taxable + gst, 2)
    promo_overlap = categories & set(promo_codes)
    return {
        "lines": lines,
        "subtotal": round(subtotal, 2),
        "discount": round(discount, 2),
        "gst": gst,
        "grand_total": math.ceil(grand_total * 100) / 100,
        "categories": categories,
        "promo_overlap": promo_overlap,
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    }
