CREATE TABLE IF NOT EXISTS production_logs (
    date TEXT,
    shift TEXT,
    line_id TEXT,
    units_produced INTEGER,
    defects INTEGER,
    operator_id TEXT
);
