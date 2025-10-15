import pandas as pd
from lifelines import KaplanMeierFitter

def km_curve(df: pd.DataFrame)->pd.DataFrame:
    km=KaplanMeierFitter()
    km.fit(durations=df['time_to_event_days'], event_observed=df['written_off'])
    out=km.survival_function_.reset_index()
    out.columns=['timeline','survival_prob']
    return out
