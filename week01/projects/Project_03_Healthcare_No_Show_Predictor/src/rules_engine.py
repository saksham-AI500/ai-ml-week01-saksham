import pandas as pd
import sqlite3
import os

def rules_engine():
    base = os.path.join(os.path.dirname(__file__), '..')
    df = pd.read_csv(os.path.join(base, 'data', 'raw', 'appointments.csv'))
    
    # Date parse
    df['appointment_date'] = pd.to_datetime(df['appointment_date'])
    
    # Rules logic: prior_no_shows > 0 and sms_confirmed == 0 -> HIGH
    df['risk_flag'] = 'LOW'
    df.loc[(df['prior_no_shows'] > 0) & (df['sms_confirmed'] == 0), 'risk_flag'] = 'HIGH'
    
    # Evaluate rule vs actual (where no show = attended == 0)
    df['actual_no_show'] = (df['attended'] == 0).astype(int)
    df['pred_no_show'] = (df['risk_flag'] == 'HIGH').astype(int)
    
    confusion = pd.crosstab(df['pred_no_show'], df['actual_no_show'], rownames=['Predicted No-Show'], colnames=['Actual No-Show'])
    print(confusion)
    
    with open(os.path.join(base, 'reports', 'confusion_table.txt'), 'w') as f:
        f.write(confusion.to_string())
        
    # Baseline vs Rules Precision
    baseline = df['actual_no_show'].mean()
    if df['pred_no_show'].sum() > 0:
        precision = df[(df['pred_no_show'] == 1) & (df['actual_no_show'] == 1)].shape[0] / df['pred_no_show'].sum()
    else:
        precision = 0
        
    with open(os.path.join(base, 'reports', 'baseline_vs_rules.txt'), 'w') as f:
        f.write(f"Baseline No-Show Rate: {baseline:.2%}\n")
        f.write(f"Rules Engine Precision: {precision:.2%}\n")
        
    # SQLite
    conn = sqlite3.connect(os.path.join(base, 'data', 'sqlite', 'appointments.db'))
    df['appointment_date'] = df['appointment_date'].astype(str)
    df.to_sql('appointments', conn, if_exists='replace', index=False)
    conn.close()

if __name__ == "__main__":
    rules_engine()