"""Time-based demand forecasting and transparent replenishment recommendations."""
from pathlib import Path
import json
import math
import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
HERE=Path(__file__).resolve().parent
HOLDOUT=13

def inputs(t):
    return np.column_stack([t,np.sin(2*np.pi*t/26),np.cos(2*np.pi*t/26)])

def analyze(demand,inventory):
    if demand.duplicated(["sku","week"]).any() or inventory.sku.duplicated().any():
        raise ValueError("Duplicate SKU-week or inventory record")
    if set(demand.sku)!=set(inventory.sku) or (demand.units<0).any() or (inventory.lead_time_weeks<=0).any():
        raise ValueError("Invalid demand or inventory")
    rows,policy=[],[]
    inv=inventory.set_index("sku")
    for sku,g in demand.groupby("sku"):
        g=g.sort_values("week").reset_index(drop=True)
        weeks=pd.to_datetime(g.week)
        if len(g)<40 or not weeks.diff().dropna().eq(pd.Timedelta(days=7)).all():
            raise ValueError("Insufficient or nonweekly data")
        y=g.units.to_numpy()
        t=np.arange(len(g))
        cut=len(g)-HOLDOUT
        # Fit only on history preceding the chronological test set.
        model=LinearRegression().fit(inputs(t[:cut]),y[:cut])
        predicted=np.maximum(0,model.predict(inputs(t[cut:])))
        naive=np.full(HOLDOUT,y[cut-1])
        for i,(actual,f,base) in enumerate(zip(y[cut:],predicted,naive)):
            rows.append({"sku":sku,"week":g.week.iloc[cut+i],"actual":actual,"forecast":round(float(f),2),
                         "naive_forecast":float(base)})
        # Refit on all available history for the future recommendation.
        full=LinearRegression().fit(inputs(t),y)
        lead=int(inv.loc[sku,"lead_time_weeks"])
        stock=int(inv.loc[sku,"on_hand"])
        future=np.maximum(0,full.predict(inputs(np.arange(len(g),len(g)+lead))))
        sigma=float(np.std(y-full.predict(inputs(t)),ddof=1))
        safety=math.ceil(1.645*sigma*math.sqrt(lead)) # illustrative normal approximation
        reorder=math.ceil(sum(future))+safety
        quantity=max(0,reorder-stock)
        policy.append({"sku":sku,"on_hand":stock,"lead_time_weeks":lead,
                       "forecast_lead_time_units":round(float(sum(future)),2),"safety_stock":safety,
                       "reorder_point":reorder,"recommended_order":quantity,
                       "estimated_order_cost":round(quantity*float(inv.loc[sku,"unit_cost"]),2),
                       "status":"Reorder" if quantity else "Sufficient"})
    predictions=pd.DataFrame(rows)
    absolute=(predictions.actual-predictions.forecast).abs().sum()
    denom=predictions.actual.abs().sum()
    metrics={"test_weeks_per_sku":HOLDOUT,"sku_count":len(policy),
             "model_mae":float((predictions.actual-predictions.forecast).abs().mean()),
             "naive_mae":float((predictions.actual-predictions.naive_forecast).abs().mean()),
             "wape_pct":float(100*absolute/denom) if denom else None}
    return predictions,pd.DataFrame(policy),metrics
def main():
    out=HERE/"output";out.mkdir(exist_ok=True)
    d=pd.read_csv(HERE/"data/weekly_demand.csv")
    i=pd.read_csv(HERE/"data/inventory.csv")
    predictions,policy,metrics=analyze(d,i)
    predictions.to_csv(out/"holdout_forecasts.csv",index=False)
    policy.to_csv(out/"replenishment_plan.csv",index=False)
    (out/"metrics.json").write_text(json.dumps(metrics,indent=2)+"\n")
    fig,axes=plt.subplots(2,2,figsize=(10,6),facecolor="#0e1726",sharex=True)
    for ax,(sku,g) in zip(axes.flat,predictions.groupby("sku")):
        ax.set_facecolor("#17243a");ax.plot(range(1,len(g)+1),g.actual,label="Actual",color="#2dd4bf",lw=2)
        ax.plot(range(1,len(g)+1),g.forecast,label="Forecast",color="#38bdf8",ls="--")
        ax.plot(range(1,len(g)+1),g.naive_forecast,label="Naive",color="#9ca3af",alpha=.7,ls=":")
        ax.set_title(sku,color="white");ax.tick_params(colors="#cbd5e1")
        for s in ax.spines.values():s.set_visible(False)
        ax.grid(alpha=.15)
    handles,labels=axes.flat[0].get_legend_handles_labels()
    fig.legend(handles,labels,loc="lower center",ncol=3,labelcolor="white",frameon=False)
    fig.suptitle("Inventory demand | 13-week held-out forecast (synthetic)",color="white",fontweight="bold")
    fig.tight_layout(rect=[0,.07,1,.94]);fig.savefig(out/"forecast_evaluation.png",dpi=150,bbox_inches="tight");plt.close(fig)
    print(json.dumps(metrics,indent=2))
if __name__=="__main__":main()
