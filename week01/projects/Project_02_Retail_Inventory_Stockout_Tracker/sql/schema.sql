CREATE TABLE IF NOT EXISTS inventory (
    sku_id TEXT PRIMARY KEY,
    product_name TEXT,
    category TEXT,
    current_stock INTEGER,
    reorder_level INTEGER,
    avg_daily_sales REAL,
    unit_price REAL
);