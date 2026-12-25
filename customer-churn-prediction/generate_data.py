"""Create a fully fictional subscription dataset with a fixed random seed."""
from pathlib import Path
import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent

def generate(n=1200, seed=42):
    rng = np.random.default_rng(seed)
    tenure = rng.integers(1, 61, n)
    sessions = rng.poisson(9, n)
    tickets = rng.poisson(1.4, n)
    monthly_fee = rng.choice([199, 399, 699], n, p=[.35, .45, .20])
    contract = rng.choice(["Monthly", "Annual"], n, p=[.7,.3])
    segment = rng.choice(["Basic","Plus","Pro"], n, p=[.4,.4,.2])
    activation = rng.binomial(1,.78,n)
    # A fictional outcome with noise; no post-outcome features.
    score = (-.1 - .035*tenure - .13*sessions + .42*tickets
             + .9*(contract=="Monthly") + .0008*monthly_fee - .65*activation)
    probability = 1 / (1 + np.exp(-score))
    churn = rng.binomial(1,probability)
    return pd.DataFrame({"customer_id":[f"DEMO-{i:04d}" for i in range(n)],
         "tenure_months":tenure,"sessions_last_30d":sessions,"support_tickets_last_30d":tickets,
         "monthly_fee":monthly_fee,"contract":contract,"segment":segment,
         "activated":activation,"churn_next_30d":churn})

if __name__ == "__main__":
    data=HERE/"data"
    data.mkdir(exist_ok=True)
    generate().to_csv(data/"customers.csv",index=False)
