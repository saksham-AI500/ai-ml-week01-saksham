CREATE TABLE IF NOT EXISTS transactions (
    txn_id TEXT,
    account_id TEXT,
    amount REAL,
    description TEXT,
    txn_date TEXT,
    category TEXT,
    merchant TEXT
);