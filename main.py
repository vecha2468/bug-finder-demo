"""Entry point that reproduces the bug in buggy_utils.py."""

from buggy_utils import calculate_average


def main() -> None:
    scores: list[float] = []
    average = calculate_average(scores)
    print(f"Average score: {average}")


if __name__ == "__main__":
    main()

