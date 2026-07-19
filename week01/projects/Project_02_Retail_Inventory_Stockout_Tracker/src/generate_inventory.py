import pandas as pd
import numpy as np
import random
import os

def generate_inventory():
    np.random.seed(42)
    n = 1000
    categories = ['Dairy', 'Produce', 'Meat', 'Bakery', 'Pantry']
    
    data = {
        'sku_id': [f"SKU-{i:04d}" for i in range(1, n+1)],
        'product_name': [f"Product_{i}" for i in range(1, n+1)],
        'category': np.random.choice(categories, n),
        'current_stock': np.random.randint(0, 200, n),
        'reorder_level': np.random.randint(20, 100, n),
        'avg_daily_sales': np.random.uniform(5, 50, n).round(2),
        'unit_price': np.random.uniform(2, 50, n).round(2)
    }
    
    # Introduce nulls for data engineering task
    null_indices = np.random.choice(n, 50, replace=False)
    data['current_stock'] = data['current_stock'].astype(float)
    data['current_stock'][null_indices] = np.nan
    
    df = pd.DataFrame(data)
    out_path = os.path.join(os.path.dirname(__file__), '..', 'data', 'raw', 'inventory.csv')
    df.to_csv(out_path, index=False)
    print(f"Generated {out_path}")

if __name__ == "__main__":
    generate_inventory()