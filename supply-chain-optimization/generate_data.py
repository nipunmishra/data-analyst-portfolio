"""Generate synthetic weekly demand and inventory policy inputs."""
from pathlib import Path
import numpy as np
import pandas as pd
HERE=Path(__file__).resolve().parent
def generate(seed=42):
    rng=np.random.default_rng(seed)
    dates=pd.date_range("2024-01-01",periods=104,freq="W-MON")
    rows=[]
    policies=[]
    for sku,base,trend,stock,lead,cost in [("SKU-A",100,.35,210,2,120),("SKU-B",65,.2,65,3,80),("SKU-C",38,.15,160,1,250),("SKU-D",140,.5,280,2,90)]:
        for i,date in enumerate(dates):
            season=base*.16*np.sin(i*2*np.pi/26)
            demand=max(0,round(base+trend*i+season+rng.normal(0,base*.08)))
            rows.append((date.date().isoformat(),sku,demand))
        policies.append((sku,stock,lead,cost))
    return (pd.DataFrame(rows,columns=["week","sku","units"]),
            pd.DataFrame(policies,columns=["sku","on_hand","lead_time_weeks","unit_cost"]))
if __name__=="__main__":
    out=HERE/"data";out.mkdir(exist_ok=True)
    demand,policy=generate()
    demand.to_csv(out/"weekly_demand.csv",index=False);policy.to_csv(out/"inventory.csv",index=False)
