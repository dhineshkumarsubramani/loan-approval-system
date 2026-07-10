"""
Detailed Loan Approval System
A comprehensive loan approval system with multiple criteria and validation
"""

class LoanApprovalSystem:
    def __init__(self):
        self.min_credit_score = 650
        self.min_income_ratio = 0.25  # Income must be 25% of loan amount
        self.max_debt_to_income = 0.40  # Max 40% debt-to-income ratio
        
    def validate_inputs(self, income, credit_score, loan_amount, existing_debt=0):
        """Validate all input parameters"""
        if not isinstance(income, (int, float)) or income <= 0:
            raise ValueError("Income must be a positive number")
        if not isinstance(credit_score, int) or credit_score < 300 or credit_score > 850:
            raise ValueError("Credit score must be between 300 and 850")
        if not isinstance(loan_amount, (int, float)) or loan_amount <= 0:
            raise ValueError("Loan amount must be a positive number")
        if not isinstance(existing_debt, (int, float)) or existing_debt < 0:
            raise ValueError("Existing debt must be a non-negative number")
    
    def calculate_debt_to_income_ratio(self, income, existing_debt, loan_amount):
        """Calculate debt-to-income ratio including new loan"""
        total_debt = existing_debt + loan_amount
        return total_debt / income
    
    def evaluate_credit_score(self, credit_score):
        """Evaluate credit score and return rating"""
        if credit_score >= 750:
            return "Excellent", 1.0
        elif credit_score >= 700:
            return "Good", 0.9
        elif credit_score >= 650:
            return "Fair", 0.8
        else:
            return "Poor", 0.5
    
    def approve_loan(self, income, credit_score, loan_amount, existing_debt=0):
        """
        Comprehensive loan approval evaluation
        
        Args:
            income: Annual income
            credit_score: Credit score (300-850)
            loan_amount: Requested loan amount
            existing_debt: Existing debt obligations (default: 0)
        
        Returns:
            dict: Approval decision with details
        """
        try:
            # Validate inputs
            self.validate_inputs(income, credit_score, loan_amount, existing_debt)
            
            # Calculate ratios
            income_ratio = income / loan_amount
            dti_ratio = self.calculate_debt_to_income_ratio(income, existing_debt, loan_amount)
            
            # Evaluate credit score
            credit_rating, credit_factor = self.evaluate_credit_score(credit_score)
            
            # Apply approval criteria
            criteria_met = []
            criteria_failed = []
            
            # Credit score check
            if credit_score >= self.min_credit_score:
                criteria_met.append(f"Credit score: {credit_score} ({credit_rating})")
            else:
                criteria_failed.append(f"Credit score: {credit_score} (Minimum: {self.min_credit_score})")
            
            # Income ratio check
            if income_ratio >= (1 / self.min_income_ratio):
                criteria_met.append(f"Income ratio: {income_ratio:.2f} (Minimum: {1/self.min_income_ratio:.2f})")
            else:
                criteria_failed.append(f"Income ratio: {income_ratio:.2f} (Minimum: {1/self.min_income_ratio:.2f})")
            
            # Debt-to-income ratio check
            if dti_ratio <= self.max_debt_to_income:
                criteria_met.append(f"Debt-to-income ratio: {dti_ratio:.2%} (Maximum: {self.max_debt_to_income:.0%})")
            else:
                criteria_failed.append(f"Debt-to-income ratio: {dti_ratio:.2%} (Maximum: {self.max_debt_to_income:.0%})")
            
            # Make decision
            approved = len(criteria_failed) == 0
            
            return {
                'approved': approved,
                'credit_rating': credit_rating,
                'criteria_met': criteria_met,
                'criteria_failed': criteria_failed,
                'debt_to_income_ratio': dti_ratio,
                'income_ratio': income_ratio,
                'message': "Loan Approved" if approved else "Loan Rejected"
            }
            
        except ValueError as e:
            return {
                'approved': False,
                'error': str(e),
                'message': f"Validation Error: {str(e)}"
            }


# Example usage
if __name__ == "__main__":
    system = LoanApprovalSystem()
    
    # Test case 1: Strong candidate
    result1 = system.approve_loan(income=75000, credit_score=780, loan_amount=15000, existing_debt=5000)
    print("Test Case 1 - Strong Candidate:")
    print(f"Decision: {result1['message']}")
    print(f"Details: {result1}\n")
    
    # Test case 2: Weak candidate
    result2 = system.approve_loan(income=35000, credit_score=620, loan_amount=20000, existing_debt=10000)
    print("Test Case 2 - Weak Candidate:")
    print(f"Decision: {result2['message']}")
    print(f"Details: {result2}\n")
    
    # Test case 3: Invalid input
    result3 = system.approve_loan(income=-1000, credit_score=750, loan_amount=10000)
    print("Test Case 3 - Invalid Input:")
    print(f"Decision: {result3['message']}")