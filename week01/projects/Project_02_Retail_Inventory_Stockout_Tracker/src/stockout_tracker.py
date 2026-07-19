import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
import os
import sqlite3

def analyze():
    base = os.path.join(os.path.dirname(__file__), '..')
    raw_path = os.path.join(base, 'data', 'raw', 'inventory.csv')
    
    # --- Data Engineering ---
    df = pd.read_csv(raw_path)
    # Clean nulls
    df['current_stock'] = df['current_stock'].fillna(0)
    # Type-cast numeric columns
    df['current_stock'] = df['current_stock'].astype(int)
    df['reorder_level'] = df['reorder_level'].astype(int)
    
    # Filter critical stock
    critical_df = df[df['current_stock'] < df['reorder_level']].copy()
    
    # Rank by revenue impact (revenue_impact = missing stock * unit_price)
    critical_df['missing_stock'] = critical_df['reorder_level'] - critical_df['current_stock']
    critical_df['revenue_impact'] = critical_df['missing_stock'] * critical_df['unit_price']
    critical_df = critical_df.sort_values('revenue_impact', ascending=False)
    
    critical_path = os.path.join(base, 'outputs', 'critical_stock.csv')
    critical_df.to_csv(critical_path, index=False)
    
    # --- Data Science ---
    df['days_until_stockout'] = df['current_stock'] / df['avg_daily_sales']
    
    # Histogram of stock levels by category
    plt.figure(figsize=(10, 6))
    sns.histplot(data=df, x='current_stock', hue='category', multiple='stack')
    plt.title('Stock Levels by Category')
    plt.savefig(os.path.join(base, 'charts', 'stock_levels_hist.png'))
    
    # --- Bonus Task: 7-day projection ---
    # Projection = current_stock - (avg_daily_sales * 7)
    df['projected_7d_stock'] = df['current_stock'] - (df['avg_daily_sales'] * 7)
    df['projected_7d_stock'] = df['projected_7d_stock'].clip(lower=0)
    
    # Save processed
    df.to_csv(os.path.join(base, 'data', 'processed', 'inventory_processed.csv'), index=False)
    
    # SQLite
    conn = sqlite3.connect(os.path.join(base, 'data', 'sqlite', 'database.db'))
    df.to_sql('inventory', conn, if_exists='replace', index=False)
    conn.close()

if __name__ == "__main__":
    analyze()