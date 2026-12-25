from pathlib import Path
import json
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
HERE=Path(__file__).resolve().parent
def main():
    m=json.loads((HERE/"output/summary.json").read_text())
    fig,axes=plt.subplots(1,2,figsize=(9,4),facecolor="#0e1726")
    for ax,field,title in zip(axes,["photo_status","approval_status"],["Photo evidence","Approval status"]):
        ax.set_facecolor("#17243a")
        counts=m[field];labels=list(counts);vals=list(counts.values())
        ax.bar(labels,vals,color=["#2dd4bf","#f59e0b","#38bdf8","#818cf8"][:len(labels)])
        for idx,v in enumerate(vals):ax.text(idx,v+.09,str(v),ha="center",color="white",fontweight="bold")
        ax.set_ylim(0,max(vals+[1])+1);ax.set_title(title,color="white")
        ax.tick_params(colors="#cbd5e1");ax.spines[["top","right","bottom","left"]].set_visible(False)
    fig.suptitle("Meter reconciliation | Synthetic data",color="white",fontweight="bold")
    fig.tight_layout();fig.savefig(HERE/"output/kpi_overview.png",dpi=150,bbox_inches="tight")
    plt.close(fig)
if __name__=="__main__":main()
