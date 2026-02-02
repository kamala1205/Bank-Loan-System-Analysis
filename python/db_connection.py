import psycopg2

def get_connection():
    return psycopg2.connect(
        host="localhost",
        database="bank_loan_db",
        user="postgres",
        password="Bapun@123"
    )
