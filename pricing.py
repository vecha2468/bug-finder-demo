"""Pricing calculations used several levels below the entry point."""


def calculate_subtotal(order: dict) -> float:
    return sum(item["quantity"] * item["price"] for item in order["items"])


def choose_discount_rate(subtotal: float) -> float:
    # Intentional bug: a subtotal of exactly 100 should receive the 10% tier.
    if subtotal > 100:
        return 0.10
    if subtotal > 50:
        return 0.05
    return 0.0


def calculate_total(order: dict, tax_rate: float = 0.08) -> float:
    subtotal = calculate_subtotal(order)
    discount_rate = choose_discount_rate(subtotal)
    discounted_subtotal = subtotal * (1 - discount_rate)
    return round(discounted_subtotal * (1 + tax_rate), 2)
