import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

def plot_vintage(vint: pd.DataFrame, outpath):
    fig,ax=plt.subplots()
    for v,g in vint.groupby('vintage'):
        ax.plot(g['mob'], g['cum_rate'], label=v)
    ax.set_xlabel('MOB'); ax.set_ylabel('Cum write-off rate'); ax.set_title('Vintage Curves')
    ax.legend(ncol=2, fontsize=8)
    Path(outpath).parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(outpath, dpi=150, bbox_inches='tight'); plt.close(fig)
    return outpath

def plot_km(km: pd.DataFrame, outpath):
    fig,ax=plt.subplots(); ax.plot(km['timeline'], km['survival_prob'])
    ax.set_xlabel('Days'); ax.set_ylabel('Survival prob'); ax.set_title('KM Survival')
    Path(outpath).parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(outpath, dpi=150, bbox_inches='tight'); plt.close(fig)
    return outpath
