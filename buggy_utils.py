"""Small utility functions used by the demo application."""


def calculate_average(values: list[float]) -> float:
    """Return the arithmetic mean of ``values``.

    This function intentionally contains a bug for the bug-finder demo:
    it does not handle an empty list, so ``len(values)`` can be zero.
    """
    return sum(values) / len(values)

