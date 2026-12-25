# Sales Performance Analytics

A synthetic sales MIS case study using SQLite, SQL and Python. The analysis compares actual revenue against monthly region targets without dropping regions that have targets but no recorded sales.

## Run
```bash
python run.py
python -m unittest discover -s tests -v
```

The sample consists of seven orders and six region-month targets. `kpis.sql` aggregates order-level records before joining targets, avoiding double-counting. The resulting six rows show revenue, orders, units, targets, achievement and status.

**Sample findings:** total revenue 19,400 (synthetic currency units); February West has a target but no sales and is retained with 0% achievement; February North achieved 111.11% of its target.

## Power BI / Excel dashboard walkthrough

Import `output/monthly_region_kpis.csv` as **MonthlyKPIs**. Set revenue, target, orders and units to numeric types. Create measures:

```DAX
Revenue = SUM(MonthlyKPIs[revenue])
Target = SUM(MonthlyKPIs[target])
Achievement % = DIVIDE([Revenue], [Target])
Orders = SUM(MonthlyKPIs[orders])
```

Format Achievement % as a percentage. Use KPI cards for Revenue, Target, Achievement %, and Orders; a monthly region clustered column chart comparing revenue and target; a region slicer; and an exception table filtered to below-target rows. Use the ratio of totals rather than averaging the individual regional achievement percentages.

This repository contains the runnable dataset and SQL, not a native Power BI file or actual company results.

## Visual review

![Sales KPI dashboard preview](output/sales_dashboard.png)

Run `python visualize.py` after the SQL reporting script with matplotlib installed.
