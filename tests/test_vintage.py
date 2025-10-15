import pandas as pd
from loanrisk_ollama.vintage import vintage_curves

def test_vintage():
    df=pd.DataFrame({'business_date': pd.to_datetime(['2024-01-01','2024-01-15']), 'write_off_date': [pd.NaT, pd.Timestamp('2024-03-01')]})
    vint=vintage_curves(df, horizon_months=6)
    assert {'vintage','mob','cum_rate'}.issubset(vint.columns)
