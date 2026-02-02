CREATE DATABASE bank_loan_db;

\c bank_loan_db;

CREATE TABLE customers (
    customer_id SERIAL PRIMARY KEY,
    name VARCHAR(100),
    age INT,
    income NUMERIC,
    credit_score INT
);

CREATE TABLE loans (
    loan_id SERIAL PRIMARY KEY,
    customer_id INT REFERENCES customers(customer_id),
    loan_amount NUMERIC,
    interest_rate NUMERIC,
    tenure INT,
    loan_type VARCHAR(50),
    status VARCHAR(20)
);

CREATE TABLE emi_details (
    emi_id SERIAL PRIMARY KEY,
    loan_id INT REFERENCES loans(loan_id),
    emi_amount NUMERIC
);

CREATE TABLE risk_analysis (
    risk_id SERIAL PRIMARY KEY,
    loan_id INT REFERENCES loans(loan_id),
    risk_level VARCHAR(20)
);
