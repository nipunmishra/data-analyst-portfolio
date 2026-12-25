# Meter Reconciliation & Exception Reporting

**Business question:** Which expected monthly meter records have verified evidence, which require follow-up, and which have an independent approval decision?

This small Python project models a recurring MIS data-quality workflow. All identifiers and records are invented for demonstration; they are not derived from employer data.

## Data model and logic

The grain is one record per `month + site_id + meter_id`. Identifiers are strings to preserve leading zeros.

| Input | Description |
|---|---|
| expected.csv | Expected meter inventory by month and area |
| evidence.csv | Photo evidence identity and verification state |
| approvals.csv | Separately recorded approval decision |

The reconciliation keeps all expected keys, even without evidence. Duplicate keys and unmatched records are surfaced in the exception report instead of being silently joined. Missing approvals are Pending. Verified evidence does not imply Approved status.

## Run

Requires Python 3.9+ and the standard library (no packages to install).

```bash
python reconcile.py
python -m unittest discover -s tests -v
```

For alternate folders use `python reconcile.py --data-dir data --output-dir output`.

## Sample output

| Site | Meter | Photo | Approval |
|---|---|---|---|
| DEMO-A | 001 | Verified | Pending |
| DEMO-A | 002 | Missing | Pending |
| DEMO-B | 001 | Review | Pending |
| DEMO-C | 001 | Review | Pending |
| DEMO-D | 001 | Verified | Approved |

Five expected meters; two verified (40%), one missing, and two requiring review. One approval has been recorded. Five exceptions are emitted, including duplicate evidence and unexpected keys.

Generated files: `output/reconciliation.csv`, `output/exceptions.csv` and `output/summary.json`. The included sample output can be loaded into Excel or Power BI to build a status dashboard.

## Limitations and next steps

This is a demonstration of validation, not a production billing system. It does not inspect photo files, calculate energy consumption, or infer actual repairs. In a production workflow, extend it with meter changes, readings, audit timestamps, access controls and independent internal/external approval milestones.

## Visual review

![Photo and approval KPIs](output/kpi_overview.png)

Run `python visualize.py` after reconciliation with matplotlib installed.
