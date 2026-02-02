import numpy as np

def calculate_emi(principal, rate, tenure):
    r = rate / (12 * 100)
    t = tenure * 12
    emi = (principal * r * np.power(1 + r, t)) / (np.power(1 + r, t) - 1)
    return float(round(emi, 2))
