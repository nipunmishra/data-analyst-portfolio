"""Train and evaluate a reproducible churn classification baseline."""
from pathlib import Path
import json
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import (accuracy_score, precision_score, recall_score, f1_score,
                             roc_auc_score, average_precision_score, confusion_matrix)
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE=Path(__file__).resolve().parent
NUMERIC=["tenure_months","sessions_last_30d","support_tickets_last_30d","monthly_fee","activated"]
CATEGORICAL=["contract","segment"]
FEATURES=NUMERIC+CATEGORICAL
LABEL="churn_next_30d"

def train_evaluate(df):
    required=set(FEATURES+[LABEL,"customer_id"])
    if not required.issubset(df.columns):
        raise ValueError("Missing input columns")
    if df["customer_id"].duplicated().any() or df[list(required)].isna().any().any():
        raise ValueError("Duplicate customer ID or missing values")
    if set(df[LABEL].unique()) != {0,1}:
        raise ValueError("Expected both binary target classes")
    tr,te=train_test_split(df,test_size=.25,random_state=42,stratify=df[LABEL])
    pre=ColumnTransformer([("num",StandardScaler(),NUMERIC),
                           ("cat",OneHotEncoder(handle_unknown="ignore"),CATEGORICAL)])
    pipe=Pipeline([("pre",pre),("model",LogisticRegression(max_iter=500,class_weight="balanced",random_state=42))])
    pipe.fit(tr[FEATURES],tr[LABEL])
    probabilities=pipe.predict_proba(te[FEATURES])[:,1]
    predicted=(probabilities>=.5).astype(int)
    y=te[LABEL]
    metrics={"train_rows":len(tr),"test_rows":len(te),"test_churn_rate":float(y.mean()),
             "accuracy":accuracy_score(y,predicted),"precision":precision_score(y,predicted,zero_division=0),
             "recall":recall_score(y,predicted,zero_division=0),"f1":f1_score(y,predicted,zero_division=0),
             "roc_auc":roc_auc_score(y,probabilities),"average_precision":average_precision_score(y,probabilities),
             "majority_class_accuracy":float(max(y.mean(),1-y.mean())),
             "threshold":.5}
    cm=confusion_matrix(y,predicted,labels=[0,1])
    metrics["confusion_matrix"]=cm.tolist()
    results=te[["customer_id","segment",LABEL]].copy()
    results["churn_probability"]=probabilities
    results["predicted_churn"]=predicted
    results["risk_band"]=pd.cut(probabilities,bins=[-np.inf,.3,.6,np.inf],labels=["Low","Medium","High"])
    result=results.sort_values("churn_probability",ascending=False)
    return pipe,metrics,result
def main():
    out=HERE/"output"; out.mkdir(exist_ok=True)
    df=pd.read_csv(HERE/"data/customers.csv")
    _,m,pred=train_evaluate(df)
    (out/"metrics.json").write_text(json.dumps(m,indent=2)+"\n")
    pred.to_csv(out/"test_predictions.csv",index=False)
    risk=pred.groupby("risk_band",observed=False).agg(customers=("customer_id","count"),
                      actual_churns=(LABEL,"sum"),average_score=("churn_probability","mean")).reset_index()
    risk.to_csv(out/"risk_summary.csv",index=False)
    fig,axes=plt.subplots(1,2,figsize=(10,4.2),facecolor="#0e1726")
    for ax in axes:
        ax.set_facecolor("#17243a"); ax.tick_params(colors="#cbd5e1")
        for s in ax.spines.values():s.set_visible(False)
    ax=axes[0];im=ax.imshow(m["confusion_matrix"],cmap="Blues")
    for i in range(2):
        for j in range(2):
            val=m["confusion_matrix"][i][j]
            ax.text(j,i,str(val),ha="center",va="center",fontweight="bold",
                    color="white" if val>max(max(r) for r in m["confusion_matrix"])/2 else "#0e1726")
    ax.set_xticks([0,1],["Stay","Churn"]);ax.set_yticks([0,1],["Stay","Churn"])
    ax.set_xlabel("Predicted",color="#cbd5e1");ax.set_ylabel("Actual",color="#cbd5e1")
    ax.set_title("Held-out confusion matrix",color="white")
    ax=axes[1];names=["ROC AUC","Precision","Recall","F1"];vals=[m["roc_auc"],m["precision"],m["recall"],m["f1"]]
    ax.barh(names,vals,color=["#2dd4bf","#38bdf8","#818cf8","#f59e0b"])
    ax.set_xlim(0,1);ax.invert_yaxis();ax.set_title("Classification metrics",color="white")
    for i,v in enumerate(vals):ax.text(min(v+.03,.92),i,f"{v:.2f}",va="center",color="white")
    fig.suptitle("Customer churn | Synthetic data only",color="white",fontweight="bold",fontsize=15)
    fig.tight_layout();fig.savefig(out/"model_evaluation.png",dpi=150,bbox_inches="tight");plt.close(fig)
    print(json.dumps(m,indent=2))
if __name__=="__main__":main()
