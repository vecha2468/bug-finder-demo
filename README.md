# Automatic bug-finder demo

This is a tiny Python repository designed to reproduce and detect one bug.

## Structure

- `buggy_utils.py` contains `calculate_average`, with an intentional missing
  empty-input check.
- `main.py` imports and calls that function with an empty list.
- `test_buggy_utils.py` contains a passing case and a failing case.

## Reproduce the runtime error

```bash
python3 main.py
```

The program raises:

```text
ZeroDivisionError: division by zero
```

## Reproduce the failing test

```bash
python3 -m unittest -v
```

An automatic bug finder can use the traceback and failing test to identify
that `calculate_average` divides by `len(values)` without handling an empty
list. A likely fix is to decide on an empty-input policy, such as returning
`0` or raising a clearer `ValueError`.

