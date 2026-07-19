import pandas as pd
import numpy as np
import os
import json
import sqlite3
import matplotlib.pyplot as plt

def score_lead(row):
    score = 0
    # Budget weight (max 40)
    if row['budget_inr'] > 2000000: score += 40
    elif row['budget_inr'] > 500000: score += 20
    else: score += 5
    
    # Company size weight (max 20)
    if row['company_size'] > 1000: score += 20
    elif row['company_size'] > 100: score += 10
    
    # Engagement weight (max 25)
    if row['email_opens'] > 10: score += 25
    elif row['email_opens'] > 3: score += 10
    
    # Source weight (max 15)
    if row['source'] == 'Referral': score += 15
    elif row['source'] == 'Organic': score += 10
    elif row['source'] == 'Paid Search': score += 5
    
    return min(100, score)

def run_scorer():
    base = os.path.join(os.path.dirname(__file__), '..')
    df = pd.read_csv(os.path.join(base, 'data', 'raw', 'leads.csv'))
    
    # Validate ranges
    df = df[(df['budget_inr'] >= 0) & (df['email_opens'] >= 0)]
    
    # Apply score
    df['lead_score'] = df.apply(score_lead, axis=1)
    
    # Output scored
    df.to_csv(os.path.join(base, 'outputs', 'leads_scored.csv'), index=False)
    
    # Bonus: top 20 leads JSON
    top_20 = df.sort_values('lead_score', ascending=False).head(20)
    top_20.to_json(os.path.join(base, 'outputs', 'top_20_leads.json'), orient='records', indent=4)
    
    # Data Science: Correlate score buckets with conversion rate
    df['score_bucket'] = pd.cut(df['lead_score'], bins=[0, 25, 50, 75, 100], labels=['0-25', '26-50', '51-75', '76-100'])
    bucket_conv = df.groupby('score_bucket')['converted'].mean() * 100
    
    plt.figure(figsize=(8, 6))
    bucket_conv.plot(kind='bar', color='skyblue')
    plt.title('Conversion Rate by Lead Score Bucket')
    plt.ylabel('Conversion Rate (%)')
    plt.xlabel('Lead Score Bucket')
    plt.tight_layout()
    plt.savefig(os.path.join(base, 'charts', 'conversion_by_score.png'))
    
    # SQLite
    conn = sqlite3.connect(os.path.join(base, 'data', 'sqlite', 'leads.db'))
    df['score_bucket'] = df['score_bucket'].astype(str)
    df.to_sql('leads', conn, if_exists='replace', index=False)
    conn.close()
    print("Project 5 complete.")

if __name__ == "__main__":
    run_scorer()