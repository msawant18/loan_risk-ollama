from __future__ import annotations
import pandas as pd
from pathlib import Path

def load_csv(p):
    p=Path(p)
    if not p.exists():
        raise FileNotFoundError(f'CSV not found: {p}')
    df=pd.read_csv(p)
    df.columns=[c.strip().lower() for c in df.columns]
    for c in ['business_date','write_off_date']:
        if c in df.columns:
            df[c]=pd.to_datetime(df[c], errors='coerce')
    return df

def schema_check(df: pd.DataFrame):
    miss=[c for c in ['business_date'] if c not in df.columns]
    return {'ok': len(miss)==0, 'missing': miss}
