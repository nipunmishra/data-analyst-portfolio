from pathlib import Path
from collections import Counter
import csv
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
HERE=Path(__file__).resolve().parent
def main():
    with (HERE/"output/reconciliation.csv").open() as f:counts=Counter(r["status"] for r in csv.DictReader(f))
    labels=list(counts);values=list(counts.values())
    fig,ax=plt.subplots(figsize=(8,4),facecolor="#0e1726")
    ax.set_facecolor("#17243a")
    ax.barh(labels,values,color=["#2dd4bf" if k=="Matched" else "#f59e0b" for k in labels])
    ax.invert_yaxis();ax.tick_params(colors="#cbd5e1");ax.set_xlim(0,max(values+[1])+1)
    for i,n in enumerate(values):ax.text(n+.05,i,str(n),va="center",color="white",fontweight="bold")
    ax.spines[["top","right","bottom","left"]].set_visible(False)
    fig.suptitle("Financial reconciliation | Exception summary (synthetic)",color="white",fontweight="bold")
    fig.tight_layout();fig.savefig(HERE/"output/reconciliation_overview.png",dpi=150,bbox_inches="tight");plt.close(fig)
if __name__=="__main__":main()
