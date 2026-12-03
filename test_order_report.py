import unittest

from pricing import calculate_total
from report_pipeline import run_report


class OrderReportTests(unittest.TestCase):
    def test_regular_order_flows_through_all_layers(self) -> None:
        order = {"id": "x-1", "items": [{"name": "book", "quantity": 2, "price": 20.0}]}
        self.assertEqual(calculate_total(order), 43.2)

    def test_exactly_one_hundred_gets_ten_percent_discount(self) -> None:
        order = {"id": "x-2", "items": [{"name": "bag", "quantity": 1, "price": 100.0}]}
        # Expected: 100 * 90% * 108% = 97.20.
        self.assertEqual(calculate_total(order), 97.2)

    def test_report_contains_aggregate_values(self) -> None:
        orders = [{"id": "x-3", "items": [("pen", 1, 10.0)]}]
        report = run_report(orders)
        self.assertIn("Orders: 1", report)
        self.assertIn("Total: $10.80", report)


if __name__ == "__main__":
    unittest.main()
