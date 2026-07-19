import pandas as pd
import numpy as np
import os
import random

def generate():
    np.random.seed(42)
    n = 1500
    
    descriptions = [
        "AMAZON MARKETPLACE", "Amazon.in", "Swiggy Delivery", "SWIGGY*BANGALORE",
        "UBER TRIP", "Uber BV", "NETFLIX ENTERTAINMENT", "ZOMATO ONLINE",
        "ZOMato*Food", "Starbucks Coffee", "AIRTEL BROADBAND", "Jio Prepaid",
        "HDFC BANK ATM", "Uncategorized random POS", "AMZON" # Typo for fuzzy matching
    ]
    
    data = {
        'txn_id': [f"TXN-{i:06d}" for i in range(1, n+1)],
        'account_id': [f"ACC-{random.randint(100, 999)}" for _ in range(n)],
        'amount': np.random.uniform(50, 10000, n).round(2),
        'description': np.random.choice(descriptions, n),
        'txn_date': pd.date_range(start='2023-01-01', periods=n, freq='h').strftime('%Y-%m-%d %H:%M:%S')
    }
    
    df = pd.DataFrame(data)
    out_path = os.path.join(os.path.dirname(__file__), '..', 'data', 'raw', 'transactions.csv')
    df.to_csv(out_path, index=False)
    print("Generated transactions.csv")

if __name__ == "__main__":
    generate()