import pandas as pd

def vintage_curves(df: pd.DataFrame, horizon_months:int=24)->pd.DataFrame:
    d=df.copy()
    d['vintage']=d['business_date'].dt.to_period('M').astype(str)
    end=d.get('write_off_date').fillna(pd.Timestamp.today().normalize()) if 'write_off_date' in d.columns else pd.Timestamp.today().normalize()
    d['mob']=((end - d['business_date']).dt.days // 30).clip(lower=0)
    d['written_off']=d.get('write_off_date').notna() if 'write_off_date' in d.columns else False
    d=d[d['mob']<=horizon_months]
    d['cohort_size']=d.groupby('vintage')['vintage'].transform('count')
    agg=d.groupby(['vintage','mob']).agg(written_off_sum=('written_off','sum'),cohort_size=('cohort_size','max')).reset_index()
    agg['cum_written_off']=agg.groupby('vintage')['written_off_sum'].cumsum()
    agg['cum_rate']=agg['cum_written_off']/agg['cohort_size'].replace(0,1)
    return agg.sort_values(['vintage','mob']).reset_index(drop=True)
