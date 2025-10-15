import pandas as pd

def add_vintage(df: pd.DataFrame)->pd.DataFrame:
    out=df.copy()
    if 'business_date' in out.columns:
        out['vintage']=out['business_date'].dt.to_period('M').astype(str)
    return out

def add_flags(df: pd.DataFrame)->pd.DataFrame:
    out=df.copy()
    out['written_off']=out.get('write_off_date').notna() if 'write_off_date' in out.columns else False
    ref=pd.Timestamp.today().normalize()
    if 'business_date' in out.columns:
        end=out.get('write_off_date').fillna(ref) if 'write_off_date' in out.columns else ref
        out['time_to_event_days']=(end - out['business_date']).dt.days
    return out
