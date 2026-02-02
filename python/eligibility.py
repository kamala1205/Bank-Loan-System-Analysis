def check_eligibility(income, credit_score):
    if income >= 50000 and credit_score >= 750:
        return "Approved"
    elif credit_score >= 650:
        return "Manual Review"
    else:
        return "Rejected"

def risk_level(credit_score):
    if credit_score >= 750:
        return "Low"
    elif credit_score >= 650:
        return "Medium"
    else:
        return "High"
