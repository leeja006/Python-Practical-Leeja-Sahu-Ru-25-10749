"""
Name: Leeja Sahu
Roll Number: Ru-25-10749
Unit: Unit 2
Question: 2.1 - Modular Retail Inventory & Billing System
"""
from billing_utils import calculate_totals

INVENTORY = {
    "P101": {"name": "USB-C Cable", "category": "Electronics", "price": 350.0, "stock": 20},
    "P102": {"name": "Notebook", "category": "Stationery", "price": 120.0, "stock": 50},
    "P103": {"name": "Desk Lamp", "category": "Electronics", "price": 950.0, "stock": 10},
    "P104": {"name": "Coffee Mug", "category": "Home", "price": 280.0, "stock": 15},
}
PROMO_CATEGORIES = {"Electronics", "Home"}

def main():
    cart = [("P101", 2), ("P102", 3), ("P104", 1)]
    for code, qty in cart:
        if INVENTORY[code]["stock"] >= qty:
            INVENTORY[code]["stock"] -= qty
    invoice = calculate_totals(cart, INVENTORY, PROMO_CATEGORIES)
    print(f"=== INVOICE ({invoice['timestamp']}) ===")
    for code, name, cat, qty, price, total in invoice["lines"]:
        print(f"{code} | {name} ({cat}) | {qty} x {price:.2f} = {total:.2f}")
    print(f"Subtotal: {invoice['subtotal']:.2f} | Discount: {invoice['discount']:.2f} | GST: {invoice['gst']:.2f}")
    print(f"Grand Total: {invoice['grand_total']:.2f} | Promo Matched: {invoice['promo_overlap']}")

if __name__ == "__main__":
    main()
