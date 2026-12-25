<p align="center"><img src="./profile-banner.svg" width="100%" alt="Nipun Mishra — Data and Product Analytics"></p>

<p align="center"><strong>Data Quality • SQL Analytics • BI Reporting • Process Automation</strong></p>
<p align="center"><a href="https://github.com/nipunmishra">GitHub</a> · <a href="https://linkedin.com/in/nipun-mishra-5a5430bb">LinkedIn</a></p>

## Overview

A reproducible analytics portfolio inspired by practical MIS, reporting automation, sales analytics, product analytics and operations planning workflows. The case studies use wholly fictional datasets. They are demonstrations of methods, not employer implementations or evidence of real business results.

## Featured projects

| Project | Business question | Tools | Evidence |
|---|---|---|---|
| [Telecom meter reconciliation](meter-reconciliation/) | Which meter records need evidence or approval follow-up? | Python, CSV | [KPI chart](meter-reconciliation/output/kpi_overview.png) |
| [Sales performance dashboard](sales-performance-dashboard/) | Which regions meet revenue targets? | SQL, SQLite, Python; Power BI walkthrough | [Dashboard preview](sales-performance-dashboard/output/sales_dashboard.png) |
| [Financial reporting automation](financial-reporting-automation/) | Which ledger and bank records need review? | Python, Decimal, CSV | [Exception chart](financial-reporting-automation/output/reconciliation_overview.png) |
| [Customer churn prediction](customer-churn-prediction/) | Can an explainable model prioritize customer outreach? | Python, pandas, scikit-learn | [Evaluation](customer-churn-prediction/output/model_evaluation.png) |
| [Supply chain optimization](supply-chain-optimization/) | How much inventory should be replenished? | Python, regression, time-based holdout | [Forecast chart](supply-chain-optimization/output/forecast_evaluation.png) |

Each folder contains documented business rules, source code, synthetic data, generated outputs and tests. The Power BI-related project includes a DAX walkthrough and CSV inputs for an actual report; PNG visuals are generated with Python, not native Power BI files.

## Reproduce all results

Python 3.9+ recommended (a recent Python version compatible with the selected packages). Create a virtual environment and install the dependencies.

```bash
python -m pip install -r requirements.txt
python run_all.py
```

Individual project instructions are in each folder's README. Generated reports and charts are included for quick review.

## Skills demonstrated

- **Analytics:** SQL aggregations, KPI definitions, classifications, forecasting and evaluation.
- **Data quality:** unique-grain checks, unmatched records, duplicate handling, exact arithmetic and reproducible pipelines.
- **BI & communication:** dashboard-ready outputs, DAX guidance, clear visualizations and documented assumptions.

## About

Nipun Mishra is a data and product analytics professional with experience in telecom MIS at OMC Power, sales reporting and automation at Prayag Udyog, analytics at KD Enterprises and independent consulting. B.Tech Computer Science & Engineering, AKTU (2020).

No confidential credentials, customer records, company source data, or unverified production metrics are published in this repository.
