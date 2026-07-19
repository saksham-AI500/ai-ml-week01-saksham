import pandas as pd
import numpy as np
import os

def generate():
    np.random.seed(42)
    n = 1000
    
    # 25% conversion rate overall
    converted = np.random.choice([0, 1], p=[0.75, 0.25], size=n)
    
    # Higher budget/email opens -> higher chance of conversion
    company_size = np.where(converted == 1, np.random.randint(50, 5000, n), np.random.randint(5, 500, n))
    budget_inr = np.where(converted == 1, np.random.uniform(500000, 5000000, n), np.random.uniform(10000, 1000000, n))
    email_opens = np.where(converted == 1, np.random.randint(5, 20, n), np.random.randint(0, 5, n))
    sources = ["Organic", "Paid Search", "Referral", "Cold Call"]
    source = np.random.choice(sources, n)
    
    data = {
        'lead_id': [f"LID-{i:05d}" for i in range(1, n+1)],
        'company_size': company_size,
        'budget_inr': budget_inr.round(2),
        'email_opens': email_opens,
        'source': source,
        'converted': converted
    }
    
    df = pd.DataFrame(data)
    out_path = os.path.join(os.path.dirname(__file__), '..', 'data', 'raw', 'leads.csv')
    df.to_csv(out_path, index=False)
    print("Generated leads.csv")

if __name__ == "__main__":
    generate()