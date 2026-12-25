from pathlib import Path
import csv
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
HERE=Path(__file__).resolve().parent
def main():
    with (HERE/"output/monthly_region_kpis.csv").open() as f:rows=list(csv.DictReader(f))
    labels=[r["month"][5:]+" • "+r["region"] for r in rows]
    actual=[float(r["revenue"]) for r in rows];target=[float(r["target"] or 0) for r in rows]
    fig,ax=plt.subplots(figsize=(10,4.8),facecolor="#0e1726")
    ax.set_facecolor("#17243a")
    x=list(range(len(rows)))
    ax.bar([v-.18 for v in x],actual,.36,label="Actual",color="#2dd4bf")
    ax.bar([v+.18 for v in x],target,.36,label="Target",color="#38bdf8")
    ax.set_xticks(x,labels);ax.tick_params(colors="#cbd5e1");ax.set_ylabel("Synthetic currency units",color="#cbd5e1")
    ax.legend(labelcolor="white",frameon=False)
    ax.spines[["top","right","bottom","left"]].set_visible(False)
    ax.grid(axis="y",alpha=.15);ax.set_axisbelow(True)
    fig.suptitle(f"Sales performance | Revenue {sum(actual):,.0f} | Target {sum(target):,.0f}",color="white",fontweight="bold")
    fig.tight_layout();fig.savefig(HERE/"output/sales_dashboard.png",dpi=150,bbox_inches="tight")
    plt.close(fig)
if __name__=="__main__":main()
