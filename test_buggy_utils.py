import unittest

from buggy_utils import calculate_average


class CalculateAverageTests(unittest.TestCase):
    def test_average_of_values(self) -> None:
        self.assertEqual(calculate_average([10, 20, 30]), 20)

    def test_empty_input_returns_zero(self) -> None:
        """This test exposes the intentional bug."""
        self.assertEqual(calculate_average([]), 0)


if __name__ == "__main__":
    unittest.main()

