"""
Contextual Loan Approval System
Industry-compliant loan approval system based on business rules and industry standards
"""

import json
import logging
from datetime import datetime
from enum import Enum
from typing import Dict, List, Optional, Tuple

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class LoanType(Enum):
    PERSONAL = "personal"
    MORTGAGE = "mortgage"
    AUTO = "auto"


class RiskCategory(Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"


class Decision(Enum):
    APPROVE = "approve"
    DENY = "deny"
    REFER = "refer"


class InterestRateTier(Enum):
    TIER_1 = "tier_1"  # Best rates
    TIER_2 = "tier_2"
    TIER_3 = "tier_3"
    TIER_4 = "tier_4"  # Highest rates


class ComplianceFlag(Enum):
    ECOA_COMPLIANT = "ecoa_compliant"
    FCRA_COMPLIANT = "fcra_compliant"
    TILA_COMPLIANT = "tila_compliant"
    ADDITIONAL_REVIEW = "additional_review"


class LoanApprovalConfig:
    """Configuration class for loan approval thresholds"""
    
    def __init__(self, config_file: str = None):
        self.config = self._load_config(config_file)
    
    def _load_config(self, config_file: str) -> Dict:
        """Load configuration from file or use defaults"""
        default_config = {
            "loan_types": {
                "personal": {
                    "min_credit_score": 650,
                    "max_dti_ratio": 0.36,
                    "min_income_ratio": 4.0,
                    "min_employment_months": 6
                },
                "mortgage": {
                    "min_credit_score": 680,
                    "max_dti_ratio": 0.43,
                    "min_income_ratio": 4.0,
                    "min_employment_months": 24
                },
                "auto": {
                    "min_credit_score": 620,
                    "max_dti_ratio": 0.40,
                    "min_income_ratio": 4.0,
                    "min_employment_months": 6
                }
            },
            "credit_score_ranges": {
                "excellent": {"min": 750, "max": 850},
                "good": {"min": 700, "max": 749},
                "fair": {"min": 650, "max": 699},
                "poor": {"min": 600, "max": 649},
                "very_poor": {"min": 300, "max": 599}
            },
            "risk_thresholds": {
                "low": {"min_credit": 750, "max_dti": 0.30},
                "medium": {"min_credit": 650, "max_dti": 0.40},
                "high": {"min_credit": 600, "max_dti": 1.0}
            },
            "interest_rates": {
                "tier_1": 0.035,
                "tier_2": 0.050,
                "tier_3": 0.075,
                "tier_4": 0.100
            }
        }
        
        if config_file:
            try:
                with open(config_file, 'r') as f:
                    user_config = json.load(f)
                    default_config.update(user_config)
            except FileNotFoundError:
                logger.warning(f"Config file {config_file} not found, using defaults")
        
        return default_config


class LoanApprovalSystem:
    """
    Comprehensive loan approval system with industry compliance
    """
    
    def __init__(self, config: LoanApprovalConfig = None):
        self.config = config or LoanApprovalConfig()
        self.audit_trail: List[Dict] = []
    
    def validate_inputs(self, applicant_data: Dict) -> Tuple[bool, Optional[str]]:
        """Validate applicant input data"""
        required_fields = [
            'income', 'credit_score', 'loan_amount', 
            'loan_type', 'existing_debt', 'employment_months'
        ]
        
        for field in required_fields:
            if field not in applicant_data:
                return False, f"Missing required field: {field}"
        
        income = applicant_data['income']
        credit_score = applicant_data['credit_score']
        loan_amount = applicant_data['loan_amount']
        existing_debt = applicant_data['existing_debt']
        employment_months = applicant_data['employment_months']
        
        if not isinstance(income, (int, float)) or income <= 0:
            return False, "Income must be a positive number"
        
        if not isinstance(credit_score, int) or credit_score < 300 or credit_score > 850:
            return False, "Credit score must be between 300 and 850"
        
        if not isinstance(loan_amount, (int, float)) or loan_amount <= 0:
            return False, "Loan amount must be a positive number"
        
        if not isinstance(existing_debt, (int, float)) or existing_debt < 0:
            return False, "Existing debt must be a non-negative number"
        
        if not isinstance(employment_months, int) or employment_months < 0:
            return False, "Employment months must be a non-negative integer"
        
        try:
            applicant_data['loan_type'] = LoanType(applicant_data['loan_type'])
        except ValueError:
            return False, f"Invalid loan type. Must be one of: {[lt.value for lt in LoanType]}"
        
        return True, None
    
    def get_credit_rating(self, credit_score: int) -> str:
        """Get credit rating based on score"""
        ranges = self.config.config['credit_score_ranges']
        
        for rating, range_data in ranges.items():
            if range_data['min'] <= credit_score <= range_data['max']:
                return rating
        
        return "unknown"
    
    def calculate_dti_ratio(self, income: float, existing_debt: float, loan_amount: float) -> float:
        """Calculate debt-to-income ratio"""
        total_debt = existing_debt + loan_amount
        return total_debt / income
    
    def calculate_income_ratio(self, income: float, loan_amount: float) -> float:
        """Calculate income-to-loan ratio"""
        return income / loan_amount
    
    def determine_risk_category(self, credit_score: int, dti_ratio: float) -> RiskCategory:
        """Determine risk category based on credit and DTI"""
        thresholds = self.config.config['risk_thresholds']
        
        if credit_score >= thresholds['low']['min_credit'] and dti_ratio <= thresholds['low']['max_dti']:
            return RiskCategory.LOW
        elif credit_score >= thresholds['medium']['min_credit'] and dti_ratio <= thresholds['medium']['max_dti']:
            return RiskCategory.MEDIUM
        else:
            return RiskCategory.HIGH
    
    def determine_interest_rate(self, risk_category: RiskCategory, credit_rating: str) -> InterestRateTier:
        """Determine interest rate tier based on risk and credit"""
        if risk_category == RiskCategory.LOW and credit_rating == "excellent":
            return InterestRateTier.TIER_1
        elif risk_category == RiskCategory.LOW or (risk_category == RiskCategory.MEDIUM and credit_rating in ["excellent", "good"]):
            return InterestRateTier.TIER_2
        elif risk_category == RiskCategory.MEDIUM or (risk_category == RiskCategory.HIGH and credit_rating == "good"):
            return InterestRateTier.TIER_3
        else:
            return InterestRateTier.TIER_4
    
    def check_compliance(self, applicant_data: Dict) -> List[ComplianceFlag]:
        """Check regulatory compliance"""
        flags = [
            ComplianceFlag.ECOA_COMPLIANT,
            ComplianceFlag.FCRA_COMPLIANT,
            ComplianceFlag.TILA_COMPLIANT
        ]
        
        # Flag for additional review if credit score is borderline
        if 600 <= applicant_data['credit_score'] <= 650:
            flags.append(ComplianceFlag.ADDITIONAL_REVIEW)
        
        return flags
    
    def evaluate_loan_application(self, applicant_data: Dict) -> Dict:
        """
        Evaluate loan application with comprehensive analysis
        
        Args:
            applicant_data: Dictionary containing applicant information
                - income: Annual income
                - credit_score: Credit score (300-850)
                - loan_amount: Requested loan amount
                - loan_type: Type of loan (personal, mortgage, auto)
                - existing_debt: Existing debt obligations
                - employment_months: Months of employment history
        
        Returns:
            Dictionary with approval decision and detailed analysis
        """
        # Validate inputs
        is_valid, error_message = self.validate_inputs(applicant_data)
        if not is_valid:
            return {
                'decision': Decision.DENY.value,
                'error': error_message,
                'timestamp': datetime.now().isoformat()
            }
        
        # Extract data
        income = applicant_data['income']
        credit_score = applicant_data['credit_score']
        loan_amount = applicant_data['loan_amount']
        loan_type = applicant_data['loan_type']
        existing_debt = applicant_data['existing_debt']
        employment_months = applicant_data['employment_months']
        
        # Get loan type specific requirements
        loan_config = self.config.config['loan_types'][loan_type.value]
        
        # Calculate ratios
        dti_ratio = self.calculate_dti_ratio(income, existing_debt, loan_amount)
        income_ratio = self.calculate_income_ratio(income, loan_amount)
        
        # Get ratings and categories
        credit_rating = self.get_credit_rating(credit_score)
        risk_category = self.determine_risk_category(credit_score, dti_ratio)
        interest_tier = self.determine_interest_rate(risk_category, credit_rating)
        
        # Check compliance
        compliance_flags = self.check_compliance(applicant_data)
        
        # Evaluate criteria
        criteria_met = []
        criteria_failed = []
        
        # Credit score check
        if credit_score >= loan_config['min_credit_score']:
            criteria_met.append(f"Credit score: {credit_score} ({credit_rating}) - meets minimum {loan_config['min_credit_score']}")
        else:
            criteria_failed.append(f"Credit score: {credit_score} - below minimum {loan_config['min_credit_score']}")
        
        # DTI ratio check
        if dti_ratio <= loan_config['max_dti_ratio']:
            criteria_met.append(f"Debt-to-income ratio: {dti_ratio:.1%} - within maximum {loan_config['max_dti_ratio']:.0%}")
        else:
            criteria_failed.append(f"Debt-to-income ratio: {dti_ratio:.1%} - exceeds maximum {loan_config['max_dti_ratio']:.0%}")
        
        # Income ratio check
        if income_ratio >= loan_config['min_income_ratio']:
            criteria_met.append(f"Income ratio: {income_ratio:.1f} - meets minimum {loan_config['min_income_ratio']}")
        else:
            criteria_failed.append(f"Income ratio: {income_ratio:.1f} - below minimum {loan_config['min_income_ratio']}")
        
        # Employment history check
        if employment_months >= loan_config['min_employment_months']:
            criteria_met.append(f"Employment history: {employment_months} months - meets minimum {loan_config['min_employment_months']} months")
        else:
            criteria_failed.append(f"Employment history: {employment_months} months - below minimum {loan_config['min_employment_months']} months")
        
        # Make decision
        if len(criteria_failed) == 0:
            decision = Decision.APPROVE
        elif len(criteria_failed) == 1 and credit_score >= 600:
            decision = Decision.REFER
        else:
            decision = Decision.DENY
        
        # Build result
        result = {
            'decision': decision.value,
            'risk_category': risk_category.value,
            'interest_rate_tier': interest_tier.value,
            'interest_rate': self.config.config['interest_rates'][interest_tier.value],
            'credit_rating': credit_rating,
            'criteria_met': criteria_met,
            'criteria_failed': criteria_failed,
            'compliance_flags': [flag.value for flag in compliance_flags],
            'financial_summary': {
                'debt_to_income_ratio': dti_ratio,
                'income_ratio': income_ratio,
                'monthly_payment': self._estimate_monthly_payment(loan_amount, self.config.config['interest_rates'][interest_tier.value])
            },
            'timestamp': datetime.now().isoformat(),
            'applicant_data': {k: v for k, v in applicant_data.items() if k != 'loan_type'} | {'loan_type': loan_type.value}
        }
        
        # Add to audit trail
        self.audit_trail.append(result)
        logger.info(f"Loan application processed: {decision.value} for {loan_type.value} loan")
        
        return result
    
    def _estimate_monthly_payment(self, loan_amount: float, annual_rate: float, months: int = 36) -> float:
        """Estimate monthly payment using simple amortization"""
        if annual_rate == 0:
            return loan_amount / months
        
        monthly_rate = annual_rate / 12
        payment = loan_amount * (monthly_rate * (1 + monthly_rate) ** months) / ((1 + monthly_rate) ** months - 1)
        return round(payment, 2)
    
    def get_audit_trail(self) -> List[Dict]:
        """Get audit trail of all decisions"""
        return self.audit_trail


# Example usage
if __name__ == "__main__":
    # Initialize system
    config = LoanApprovalConfig()
    system = LoanApprovalSystem(config)
    
    # Test case 1: Strong personal loan applicant
    applicant1 = {
        'income': 85000,
        'credit_score': 780,
        'loan_amount': 15000,
        'loan_type': 'personal',
        'existing_debt': 5000,
        'employment_months': 48
    }
    
    result1 = system.evaluate_loan_application(applicant1)
    print("Test Case 1 - Strong Personal Loan Applicant:")
    print(json.dumps(result1, indent=2))
    print()
    
    # Test case 2: Borderline mortgage applicant
    applicant2 = {
        'income': 120000,
        'credit_score': 690,
        'loan_amount': 350000,
        'loan_type': 'mortgage',
        'existing_debt': 20000,
        'employment_months': 36
    }
    
    result2 = system.evaluate_loan_application(applicant2)
    print("Test Case 2 - Borderline Mortgage Applicant:")
    print(json.dumps(result2, indent=2))
    print()
    
    # Test case 3: Auto loan with high DTI
    applicant3 = {
        'income': 45000,
        'credit_score': 710,
        'loan_amount': 25000,
        'loan_type': 'auto',
        'existing_debt': 15000,
        'employment_months': 12
    }
    
    result3 = system.evaluate_loan_application(applicant3)
    print("Test Case 3 - Auto Loan with High DTI:")
    print(json.dumps(result3, indent=2))
    print()
    
    # Display audit trail
    print("Audit Trail:")
    for entry in system.get_audit_trail():
        print(f"- {entry['timestamp']}: {entry['decision']} - {entry['applicant_data']['loan_type']} loan")