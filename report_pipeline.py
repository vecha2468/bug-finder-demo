"""Orchestration and presentation for the order-report demo."""

from order_data import load_orders
from pricing import calculate_total


def run_report(raw_orders: list[dict]) -> str:
    orders = load_orders(raw_orders)
    summary = summarize_orders(orders)
    return format_report(summary)


def summarize_orders(orders: list[dict]) -> dict:
    totals = [calculate_total(order) for order in orders]
    return {
        "count": len(orders),
        "total": round(sum(totals), 2),
        "average": round(sum(totals) / len(totals), 2),
    }


def format_report(summary: dict) -> str:
    return (
        f"Orders: {summary['count']}\n"
        f"Total: ${summary['total']:.2f}\n"
        f"Average: ${summary['average']:.2f}"
    )
