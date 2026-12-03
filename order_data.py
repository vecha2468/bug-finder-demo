"""Input parsing and validation for the order-report demo."""


def load_orders(raw_orders: list[dict]) -> list[dict]:
    return [normalize_order(order) for order in raw_orders if validate_order(order)]


def normalize_order(order: dict) -> dict:
    return {
        "id": str(order["id"]).strip().upper(),
        "shipping": order.get("shipping", "standard"),
        "items": [
            {"name": name, "quantity": int(quantity), "price": float(price)}
            for name, quantity, price in order["items"]
        ],
    }


def validate_order(order: dict) -> bool:
    return bool(order.get("id")) and bool(order.get("items"))
