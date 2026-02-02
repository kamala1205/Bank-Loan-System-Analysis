import sys
import os
from flask import Flask, render_template, request
import pandas as pd

# Access python backend folder
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "python")))

from eligibility import check_eligibility, risk_level
from emi import calculate_emi
from db_connection import get_connection

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def loan():
    result = None

    if request.method == "POST":
        # -------- SAME INPUTS AS main.py --------
        name = request.form["name"]
        age = int(request.form["age"])
        income = float(request.form["income"])
        credit_score = int(request.form["credit_score"])
        loan_amount = float(request.form["loan_amount"])
        interest_rate = float(request.form["interest_rate"])
        tenure = int(request.form["tenure"])
        loan_type = request.form["loan_type"]

        # -------- SAME LOGIC AS main.py --------
        status = check_eligibility(income, credit_score)
        risk = risk_level(credit_score)
        emi = calculate_emi(loan_amount, interest_rate, tenure)

        # -------- SAME DB INSERT AS main.py --------
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO customers (name, age, income, credit_score)
            VALUES (%s, %s, %s, %s)
            RETURNING customer_id
        """, (name, age, income, credit_score))
        customer_id = cursor.fetchone()[0]

        cursor.execute("""
            INSERT INTO loans (customer_id, loan_amount, interest_rate, tenure, loan_type, status)
            VALUES (%s, %s, %s, %s, %s, %s)
            RETURNING loan_id
        """, (customer_id, loan_amount, interest_rate, tenure, loan_type, status))
        loan_id = cursor.fetchone()[0]

        cursor.execute("""
            INSERT INTO risk_analysis (loan_id, risk_level)
            VALUES (%s, %s)
        """, (loan_id, risk))

        cursor.execute("""
            INSERT INTO emi_details (loan_id, emi_amount)
            VALUES (%s, %s)
        """, (loan_id, emi))

        conn.commit()
        cursor.close()
        conn.close()

        # -------- SAME CSV WRITE AS main.py --------
        csv_path = os.path.abspath(os.path.join(
            os.path.dirname(__file__), "..", "excel", "bank_loan_report.csv"
        ))

        columns = [
            "name",
            "age",
            "income",
            "credit_score",
            "loan_amount",
            "interest_rate",
            "tenure",
            "loan_type",
            "status",
            "risk_level",
            "emi_amount"
        ]

        row = [[
            name,
            age,
            income,
            credit_score,
            loan_amount,
            interest_rate,
            tenure,
            loan_type,
            status,
            risk,
            emi
        ]]

        df = pd.DataFrame(row, columns=columns)

        if not os.path.exists(csv_path):
            df.to_csv(csv_path, index=False)
        else:
            df.to_csv(csv_path, mode="a", header=False, index=False)

        # -------- RESULT FOR UI --------
        result = {
            "status": status,
            "risk": risk,
            "emi": emi
        }

    return render_template("loan_form.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)
