from __future__ import annotations
import os
from .data import load_csv, schema_check
from .preprocess import add_vintage, add_flags
from .vintage import vintage_curves
from .survival import km_curve
from .charts import plot_vintage, plot_km
from .llm import narrate

def build_report(csv_path: str, out_md: str='outputs/loan_report.md')->str:
    df=load_csv(csv_path)
    chk=schema_check(df)
    if not chk['ok']:
        raise ValueError(f"Missing required columns: {chk['missing']}")
    df=add_vintage(df); df=add_flags(df)
    vint=vintage_curves(df)
    km=km_curve(df)
    # Summaries
    overall=float(vint['cum_rate'].max()) if len(vint)>0 else 0.0
    cohort_max=vint.groupby('vintage')['cum_rate'].max().to_dict() if len(vint)>0 else {}
    surv180=float(km[km['timeline']>=180]['survival_prob'].head(1).fillna(method='ffill').tail(1).values[0]) if len(km)>0 else None
    vintage_png=plot_vintage(vint, 'outputs/vintage_curves.png')
    km_png=plot_km(km, 'outputs/survival_km.png')
    summary={'rows': len(df), 'overall_cum_writeoff_max': overall, 'cohort_max_cum_rate': cohort_max, 'survival_prob_180d': surv180}
    story=narrate(summary)
    os.makedirs(os.path.dirname(out_md), exist_ok=True)
    with open(out_md,'w',encoding='utf-8') as f:
        f.write('# Loan Risk Report\n\n')
        f.write('**Dataset**\n\n')
        f.write(f"- Rows: {len(df)}\n\n")
        f.write('**Charts**\n\n')
        f.write(f"![Vintage]({vintage_png})\n\n")
        f.write(f"![KM]({km_png})\n\n")
        f.write('**LLM Summary**\n\n'+story+'\n\n')
        f.write('> _Educational use only. Not financial advice._\n')
    return out_md
