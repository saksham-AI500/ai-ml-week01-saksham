import pandas as pd
import os
import json
import sqlite3
import matplotlib.pyplot as plt
from rapidfuzz import process, fuzz

def load_categories(config_path):
    with open(config_path, 'r') as f:
        return json.load(f)

def tag_transaction(desc, categories):
    desc_norm = desc.strip().lower()
    
    # Exact/substring match
    for category, keywords in categories.items():
        for keyword in keywords:
            if keyword in desc_norm:
                return category
                
    # Bonus: Fuzzy matching
    # Flatten keywords
    all_keywords = {kw: cat for cat, keywords in categories.items() for kw in keywords}
    # split desc into words to check against keywords
    words = desc_norm.split()
    for word in words:
        if len(word) > 3:
            match = process.extractOne(word, list(all_keywords.keys()), scorer=fuzz.ratio)
            if match and match[1] >= 85: # 85% match threshold
                return all_keywords[match[0]]
                
    return "Uncategorized"

def run_tagger():
    base = os.path.join(os.path.dirname(__file__), '..')
    df = pd.read_csv(os.path.join(base, 'data', 'raw', 'transactions.csv'))
    
    cats = load_categories(os.path.join(base, 'src', 'categories.json'))
    
    # Apply tagging
    df['category'] = df['description'].apply(lambda x: tag_transaction(x, cats))
    
    # Save output
    df.to_csv(os.path.join(base, 'outputs', 'tagged_transactions.csv'), index=False)
    
    # Data Science: Pie chart
    cat_spend = df.groupby('category')['amount'].sum()
    plt.figure(figsize=(10, 8))
    plt.pie(cat_spend, labels=cat_spend.index, autopct='%1.1f%%', startangle=140)
    plt.title('Total Spend by Category')
    plt.savefig(os.path.join(base, 'charts', 'spend_by_category.png'))
    
    # Top 5 Merchants (naive extraction of first word as merchant)
    df['merchant'] = df['description'].apply(lambda x: str(x).split()[0].upper().replace('*', ''))
    top_5 = df.groupby('merchant')['amount'].sum().sort_values(ascending=False).head(5)
    with open(os.path.join(base, 'reports', 'top_5_merchants.txt'), 'w') as f:
        f.write("Top 5 Merchants by Volume:\n")
        f.write(top_5.to_string())
        
    # SQLite
    conn = sqlite3.connect(os.path.join(base, 'data', 'sqlite', 'transactions.db'))
    df.to_sql('transactions', conn, if_exists='replace', index=False)
    conn.close()

if __name__ == "__main__":
    run_tagger()