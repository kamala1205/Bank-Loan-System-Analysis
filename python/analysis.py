import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from db_connection import get_connection

conn = get_connection()

query = """
SELECT c.income, c.credit_score,
       l.loan_amount, l.status,
       e.emi_amount,
       r.risk_level
FROM customers c
JOIN loans l ON c.customer_id = l.customer_id
JOIN emi_details e ON l.loan_id = e.loan_id
JOIN risk_analysis r ON l.loan_id = r.loan_id
"""

df = pd.read_sql(query, conn)

print(df.describe())

plt.figure()
df["status"].value_counts().plot(kind="bar")
plt.title("Loan Status Distribution")
plt.show()

plt.figure()
sns.scatterplot(x="credit_score", y="loan_amount", hue="risk_level", data=df)
plt.title("Credit Score vs Loan Amount")
plt.show()

conn.close()
