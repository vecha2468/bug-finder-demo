# Layered automatic bug-finder benchmark

This repository is a deliberately small Python system for testing an automatic
bug finder. It has a multi-file call chain rather than putting the defect next
to the entry point.

## Call chain

```text
main.main
  -> report_pipeline.run_report
    -> order_data.load_orders
      -> order_data.normalize_order / validate_order
    -> report_pipeline.summarize_orders
      -> pricing.calculate_total
        -> pricing.calculate_subtotal
        -> pricing.choose_discount_rate  <-- intentional bug
    -> report_pipeline.format_report
```

There are 10 functions across four application files. The intentional defect is
in `pricing.choose_discount_rate`: a subtotal of exactly `$100` incorrectly
misses the 10% discount tier because the comparison uses `>` instead of `>=`.

## Run it

```bash
python3 main.py
python3 -m unittest -v
```

`main.py` now exercises the exact `$100` boundary through the full nested call
chain. It runs to completion but reports the wrong total for that order because
the bug is a logic error, not a crash. The test suite has one intentional failure.
An automatic bug finder should use
the failing assertion and trace the call graph back through
`calculate_total` to `choose_discount_rate`. The expected fix is:

```python
if subtotal >= 100:
```

The other tests provide a regression check and show that the full pipeline is
otherwise working.
