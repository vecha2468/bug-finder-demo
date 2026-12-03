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
        -> pricing.choose_discount_rate
        -> pricing.calculate_total  <-- intentional bug: missing shipping_fee
    -> report_pipeline.format_report
```

There are 10 functions across four application files. The intentional defect is
in `pricing.calculate_total`: an express order is allowed through validation,
but the function directly indexes the optional `shipping_fee` field. The sample
express order omits that field, so the nested call chain raises `KeyError`.

## Run it

```bash
python3 main.py
python3 -m unittest -v
```

`main.py` exercises the express-order path through the full nested call chain
and fails with a `KeyError: 'shipping_fee'`. An automatic bug finder should use
the traceback to locate `calculate_total`. The expected fix is to define a
default shipping fee or validate the field before indexing it, for example:

```python
shipping_fee = order.get("shipping_fee", 0.0)
```

The other tests provide a regression check and show that the full pipeline is
otherwise working.
