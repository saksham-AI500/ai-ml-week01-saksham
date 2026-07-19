import csv
import random
from datetime import datetime, timedelta

def generate():
    out_path = "c:/Users/saksham/OneDrive/Desktop/week_5/Project_01_Manufacturing_Defect_Rate_Analyzer/data/raw/production_logs.csv"
    start_date = datetime(2023, 1, 1)
    
    with open(out_path, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["date", "shift", "line_id", "units_produced", "defects", "operator_id"])
        
        for i in range(600):
            current_date = (start_date + timedelta(days=i//3)).strftime("%Y-%m-%d")
            shift = ["Morning", "Evening", "Night"][i % 3]
            line_id = random.choice(["Line A", "Line B", "Line C"])
            
            # Line B has a higher defect rate as per the business problem
            if line_id == "Line B":
                units = random.randint(800, 1200)
                defects = random.randint(20, 60) # High defect rate
            else:
                units = random.randint(900, 1500)
                defects = random.randint(5, 20)
                
            operator_id = f"OP-{random.randint(100, 150)}"
            writer.writerow([current_date, shift, line_id, units, defects, operator_id])

if __name__ == "__main__":
    generate()
    print("Data generated successfully.")
