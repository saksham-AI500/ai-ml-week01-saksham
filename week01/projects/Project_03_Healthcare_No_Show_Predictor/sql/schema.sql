CREATE TABLE IF NOT EXISTS appointments (
    patient_id TEXT,
    age INTEGER,
    appointment_date TEXT,
    prior_no_shows INTEGER,
    sms_confirmed INTEGER,
    distance_km REAL,
    attended INTEGER,
    risk_flag TEXT
);