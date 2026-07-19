import pandas as pd
import numpy as np
import os

def generate():
    np.random.seed(42)
    n = 1000
    
    # 18% no show rate
    attended = np.random.choice([0, 1], p=[0.18, 0.82], size=n)
    
    # Features correlated with no-show:
    prior_no_shows = np.where(attended == 0, np.random.randint(0, 5, n), np.random.randint(0, 2, n))
    sms_confirmed = np.where(attended == 0, np.random.choice([0, 1], p=[0.8, 0.2], size=n), np.random.choice([0, 1], p=[0.3, 0.7], size=n))
    
    data = {
        'patient_id': [f"PID-{i:04d}" for i in range(1, n+1)],
        'age': np.random.randint(18, 90, n),
        'appointment_date': pd.date_range(start='2023-01-01', periods=n, freq='h').strftime('%Y-%m-%d %H:%M:%S'),
        'prior_no_shows': prior_no_shows,
        'sms_confirmed': sms_confirmed,
        'distance_km': np.random.uniform(1, 50, n).round(1),
        'attended': attended
    }
    
    df = pd.DataFrame(data)
    out_path = os.path.join(os.path.dirname(__file__), '..', 'data', 'raw', 'appointments.csv')
    df.to_csv(out_path, index=False)
    print("Generated appointments.csv")

if __name__ == "__main__":
    generate()