import pandas as pd
import os

# Paths
csv_path = os.path.abspath(os.path.join(
    os.path.dirname(__file__), "..", "excel", "bank_loan_report.csv"
))

excel_path = os.path.abspath(os.path.join(
    os.path.dirname(__file__), "..", "excel", "bank_loan_report.xlsx"
))

# Read CSV
df = pd.read_csv(csv_path)

# Write Excel (OVERWRITE every time)
df.to_excel(excel_path, index=False)

print("Excel report updated successfully!")
