# Business Rules for Loan Approval System

## Core Requirements
1. System must handle multiple loan types (personal, mortgage, auto)
2. Must implement risk-based pricing
3. Must provide audit trail for all decisions
4. Must be compliant with regulatory requirements

## Approval Criteria
- Credit score: Minimum 650 for personal loans, 680 for mortgages, 620 for auto
- Income ratio: Minimum 4:1 for all loan types
- Debt-to-income: Maximum 36% for personal, 43% for mortgages, 40% for auto
- Employment history: Minimum 6 months required

## Risk Assessment
- Low risk: Credit score 750+, DTI < 30%
- Medium risk: Credit score 650-749, DTI 30-40%
- High risk: Credit score 600-649, DTI > 40%

## Output Requirements
- Decision (Approve/Deny/Refer to underwriter)
- Risk category
- Interest rate tier based on risk
- Detailed explanation of decision
- All factors considered
- Compliance flags if any

## Technical Requirements
- Modular design for easy updates
- Configuration file for thresholds
- Logging capability
- Input sanitization
- Error handling
- Unit tests