# Supply Chain Optimization | Demand Forecasting

**Business objective:** Use demand history and inventory policy inputs to recommend an illustrative replenishment quantity by SKU. All data is synthetic.

## Data and grain

- `weekly_demand.csv`: 104 weekly periods for four fictional SKUs, with historical units demanded.
- `inventory.csv`: SKU-level current on-hand units, replenishment lead time in weeks, and illustrative unit cost.

| Key | Fields |
|---|---|
| SKU + week | units |
| SKU | on_hand, lead_time_weeks, unit_cost |

## Method

Fit a trend-plus-seasonality linear regression model to each SKU's historical data excluding the final 13 weeks. Compare predictions against a last-observation naive forecast. Evaluate on the chronological holdout to avoid future-data leakage.

For the future replenishment example, refit on full history and forecast demand over the lead-time horizon. Estimate illustrative safety stock as 1.645 × residual standard deviation × square root of lead time. Set reorder point to rounded-up expected lead-time demand plus safety stock. Recommended order = max(0, reorder point minus on-hand inventory).

![Held-out demand forecasting](output/forecast_evaluation.png)

## Reproduce

```bash
python -m pip install -r requirements.txt
python generate_data.py
python run.py
python -m unittest discover -s tests -v
```

Outputs: held-out forecasts, replenishment plan, model-vs-naive metrics and forecast chart. The recommendation assumes no open purchase orders or backorders and constant lead time; real-world reorder policies need actual service levels, stockout costs, supplier constraints and backtesting. No financial savings are claimed from the synthetic data.

### Sample holdout results

Across 52 synthetic SKU-week observations: model MAE 5.44 units versus 14.96 for the naive baseline; WAPE 5.23%. The synthetic generator includes a trend and seasonality similar to the chosen model, so these results are illustrative and do not establish generalization to actual inventory demand.
