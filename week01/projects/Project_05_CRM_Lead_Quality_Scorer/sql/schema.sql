CREATE TABLE IF NOT EXISTS leads (
    lead_id TEXT,
    company_size INTEGER,
    budget_inr REAL,
    email_opens INTEGER,
    source TEXT,
    converted INTEGER,
    lead_score INTEGER,
    score_bucket TEXT
);