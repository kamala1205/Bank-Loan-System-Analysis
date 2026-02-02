from db_connection import get_connection
from eligibility import check_eligibility, risk_level
from emi import calculate_emi
import pandas as pd
import os
from datetime import datetime


print("===== BANK LOAN MANAGEMENT SYSTEM =====")

# ---------- USER INPUT ----------
name = input("Customer Name: ")
age = int(input("Age: "))
income = float(input("Monthly Income: "))
credit_score = int(input("Credit Score: "))
loan_amount = float(input("Loan Amount: "))
interest_rate = float(input("Interest Rate (%): "))
tenure = int(input("Tenure (Years): "))
loan_type = input("Loan Type (Home/Car/Personal): ")

# ---------- BUSINESS LOGIC ----------
status = check_eligibility(income, credit_score)
risk = risk_level(credit_score)
emi = calculate_emi(loan_amount, interest_rate, tenure)

# ---------- DATABASE INSERT ----------
conn = get_connection()
cursor = conn.cursor()

cursor.execute("""
INSERT INTO customers (name, age, income, credit_score)
VALUES (%s, %s, %s, %s) RETURNING customer_id
""", (name, age, income, credit_score))
customer_id = cursor.fetchone()[0]

cursor.execute("""
INSERT INTO loans (customer_id, loan_amount, interest_rate, tenure, loan_type, status)
VALUES (%s, %s, %s, %s, %s, %s) RETURNING loan_id
""", (customer_id, loan_amount, interest_rate, tenure, loan_type, status))
loan_id = cursor.fetchone()[0]

cursor.execute("""
INSERT INTO emi_details (loan_id, emi_amount)
VALUES (%s, %s)
""", (loan_id, emi))

cursor.execute("""
INSERT INTO risk_analysis (loan_id, risk_level)
VALUES (%s, %s)
""", (loan_id, risk))

conn.commit()
cursor.close()
conn.close()

# ---------- SAVE TO CSV (AUTO APPEND) ----------
csv_path = "../excel/bank_loan_report.csv"

row = {
    "name": name,
    "age": age,
    "income": income,
    "credit_score": credit_score,
    "loan_amount": loan_amount,
    "interest_rate": interest_rate,
    "tenure": tenure,
    "loan_type": loan_type,
    "status": status,
    "risk_level": risk,
    "emi_amount": emi
}

df_new = pd.DataFrame([row])

if os.path.exists(csv_path):
    df_new.to_csv(csv_path, mode="a", header=False, index=False)
else:
    df_new.to_csv(csv_path, index=False)

# ---------- OUTPUT ----------
print("\n--- LOAN RESULT ---")
print("Status:", status)
print("Risk Level:", risk)
print("Monthly EMI:", emi)
print("Data saved to PostgreSQL AND CSV successfully!")

# ---------- GENERATE EXCEL REPORT ----------

excel_report_path = "../excel/bank_loan_report.xlsx"

df_full = pd.read_csv(csv_path)

with pd.ExcelWriter(excel_report_path, engine="openpyxl", mode="w") as writer:
    df_full.to_excel(writer, sheet_name="Loan_Report", index=False)

print("Excel report generated successfully!")

