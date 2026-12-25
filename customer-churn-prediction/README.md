# Customer Churn Prediction

**Business objective:** Build a reproducible, explainable binary classification baseline to prioritize customers for a retention campaign. This is a demonstration with fully synthetic subscription data, not a production model or proof of employer results.

## Dataset

1,200 fictional customer records generated from a fixed seed (42).

| Field | Description |
|---|---|
| customer_id | Unique synthetic identifier (not a model feature) |
| tenure_months | Tenure at snapshot |
| sessions_last_30d | Recent engagement count |
| support_tickets_last_30d | Recent support volume |
| monthly_fee | Illustrative subscription fee |
| contract, segment | Categorical features |
| activated | Binary activation status |
| churn_next_30d | Synthetic future outcome (target, excluded from features) |

## Method

1. Validate schema, missing values and unique identifiers.
2. Split 75% training and 25% test, stratifying on churn.
3. Standardize numeric features and one-hot encode categories within a training-only preprocessing pipeline.
4. Train logistic regression with class weighting; evaluate at threshold 0.5 on held-out records.
5. Produce test-set scores and risk-band summaries for an illustrative retention workflow.

## Results

![Held-out model evaluation](output/model_evaluation.png)

The held-out test set contains 300 fictional records. ROC AUC is approximately **0.726** and churn recall **62.3%**; precision is 40%. Accuracy is 66.3%, below the 74.3% majority-class baseline, illustrating the trade-off of catching more churners. This is a transparent baseline, not a claimed production improvement.

Before deployment, validate on out-of-time real data, evaluate calibration, compare alternative models, and select the threshold based on outreach cost and retention value. Risk bands are illustrative and scores are not calibrated probabilities.

## Reproduce

```bash
python -m pip install -r requirements.txt
python generate_data.py
python run.py
python -m unittest discover -s tests -v
```

Outputs: metrics JSON, test predictions, risk summary and evaluation chart. All sample records are synthetic.
