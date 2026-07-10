# Minimal Prompt Loan Approval System

def approve_loan(income, credit_score, loan_amount):
    if credit_score > 700 and income > loan_amount * 0.2:
        return "Approved"
    else:
        return "Rejected"

# Example usage
print(approve_loan(50000, 750, 10000))
print(approve_loan(30000, 650, 15000))