# Financial Reporting Automation

A synthetic ledger-to-bank reconciliation demonstrates recurring reporting automation and exception tracking. Python uses decimal arithmetic to avoid binary floating-point rounding issues in money values.

## Run
```bash
python reconcile.py
python -m unittest discover -s tests -v
```

Two CSV sources are joined by transaction reference. The output separates exact matches, amount differences, ledger-only records, bank-only records, and duplicate references.

The example produces two exact matches, one amount mismatch of 10.00, one ledger-only reference and one bank-only reference. These are entirely fictional transactions.

## Reporting workflow

1. Import both source files.
2. Validate records and flag ambiguous duplicate keys.
3. Export the reconciled rows with status and amount difference.
4. Filter exceptions for follow-up; never treat missing records as matched.

This simplified project is not an accounting system. It does not implement multi-currency conversion, bank fees, date tolerances, accounting controls, or ERP integration.

## Visual review

![Financial reconciliation exception overview](output/reconciliation_overview.png)

Run `python visualize.py` after reconciliation with matplotlib installed.
