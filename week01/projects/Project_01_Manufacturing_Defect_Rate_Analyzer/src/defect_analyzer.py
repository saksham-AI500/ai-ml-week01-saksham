import argparse
import pandas as pd
import sqlite3
import json
import matplotlib.pyplot as plt
import os
import sys

def check_email_alert(defect_rate):
    """
    BONUS: Email-alert logic (pseudo-code) when defect rate > 2%.
    """
    if defect_rate > 0.02:
        print(f"[ALERT] Defect rate is {defect_rate:.2%}, which exceeds 2%. Sending email to management...")
        # Pseudo-code:
        # msg = create_email(to="management@plant.com", subject="High Defect Rate Alert", body="...")
        # smtp_client.send(msg)

def ingest_to_sqlite(csv_path, db_path, schema_path):
    """Loads CSV into SQLite database using the provided schema."""
    conn = sqlite3.connect(db_path)
    c = conn.cursor()
    with open(schema_path, 'r') as f:
        c.executescript(f.read())
    
    df = pd.read_csv(csv_path)
    df.to_sql("production_logs", conn, if_exists="replace", index=False)
    conn.close()

def analyze_defects(csv_path, start_date=None, end_date=None):
    """
    Computes defect rates, identifies worst shifts, and plots trend.
    """
    df = pd.read_csv(csv_path)
    df['date'] = pd.to_datetime(df['date'])
    
    if start_date:
        df = df[df['date'] >= pd.to_datetime(start_date)]
    if end_date:
        df = df[df['date'] <= pd.to_datetime(end_date)]
        
    if df.empty:
        return {"error": "No data found for the given date range."}
        
    # Calculate defect rates
    df['defect_rate'] = df['defects'] / df['units_produced']
    overall_defect_rate = df['defects'].sum() / df['units_produced'].sum()
    
    # Check bonus alert
    check_email_alert(overall_defect_rate)
    
    # Worst 3 shifts overall based on total defect rate
    shift_stats = df.groupby(['shift', 'line_id']).agg({
        'defects': 'sum',
        'units_produced': 'sum'
    }).reset_index()
    shift_stats['defect_rate'] = shift_stats['defects'] / shift_stats['units_produced']
    worst_shifts = shift_stats.sort_values(by='defect_rate', ascending=False).head(3)
    
    # Trend line for Line B (Problem child) vs others
    trend_data = df.groupby(['date', 'line_id'])['defect_rate'].mean().unstack()
    plt.figure(figsize=(10, 6))
    for col in trend_data.columns:
        plt.plot(trend_data.index, trend_data[col], marker='', linewidth=2, label=col)
    
    plt.title("Defect Rate Trend by Line")
    plt.xlabel("Date")
    plt.ylabel("Defect Rate")
    plt.legend()
    plt.grid(True)
    
    charts_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'charts'))
    os.makedirs(charts_dir, exist_ok=True)
    chart_path = os.path.join(charts_dir, 'defect_trend.png')
    plt.savefig(chart_path, dpi=300, bbox_inches='tight')
    
    summary = {
        "overall_defect_rate_percent": round(overall_defect_rate * 100, 2),
        "worst_shifts": worst_shifts.to_dict(orient="records"),
        "chart_saved_at": chart_path
    }
    return summary

def main():
    parser = argparse.ArgumentParser(description="Manufacturing Defect Analyzer")
    parser.add_argument("--date-range", type=str, help="Date range in format YYYY-MM-DD:YYYY-MM-DD", default=None)
    args = parser.parse_args()
    
    base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
    csv_path = os.path.join(base_dir, 'data', 'raw', 'production_logs.csv')
    db_path = os.path.join(base_dir, 'data', 'sqlite', 'database.db')
    schema_path = os.path.join(base_dir, 'sql', 'schema.sql')
    
    if not os.path.exists(csv_path):
        print(f"Error: {csv_path} not found. Please generate data first.", file=sys.stderr)
        sys.exit(1)
        
    ingest_to_sqlite(csv_path, db_path, schema_path)
    
    start_date = None
    end_date = None
    if args.date_range:
        try:
            start_date, end_date = args.date_range.split(":")
        except ValueError:
            print("Invalid date range format. Use YYYY-MM-DD:YYYY-MM-DD", file=sys.stderr)
            sys.exit(1)
            
    summary = analyze_defects(csv_path, start_date, end_date)
    print(json.dumps(summary, indent=4))

if __name__ == "__main__":
    main()
