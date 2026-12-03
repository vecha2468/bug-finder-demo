"""Command-line entry point for the layered order-report demo."""

from report_pipeline import run_report


def main() -> None:
    orders = [
        {"id": "A-100", "items": [("keyboard", 2, 60.0), ("mouse", 1, 20.0)]},
        {"id": "B-200", "items": [("monitor", 1, 120.0)]},
        # This exact $100 subtotal reaches the intentionally buggy discount tier.
        {"id": "C-300", "items": [("bag", 1, 100.0)]},
    ]
    print(run_report(orders))


if __name__ == "__main__":
    main()
