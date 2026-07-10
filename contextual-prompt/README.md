# Contextual Prompt Version

## Context Files Provided:
1. **industry_standards.md** - Industry credit score ranges, DTI standards, regulatory considerations
2. **business_rules.md** - Specific business requirements, approval criteria, technical requirements

## Prompt Used:
"Create a comprehensive loan approval system in Python based on the provided context files (industry_standards.md and business_rules.md). The system should:

1. Implement all loan types mentioned (personal, mortgage, auto) with different criteria
2. Use the credit score ranges and DTI standards from industry_standards.md
3. Follow the business rules exactly as specified
4. Include risk-based pricing with interest rate tiers
5. Implement regulatory compliance flags (ECOA, FCRA, TILA)
6. Provide audit trail functionality
7. Use configuration file approach for thresholds
8. Include comprehensive logging
9. Implement proper error handling and input validation
10. Use enums for type safety (LoanType, RiskCategory, Decision, InterestRateTier, ComplianceFlag)
11. Provide detailed decision explanations with all factors considered
12. Calculate estimated monthly payments
13. Support three decision types: Approve, Deny, Refer to underwriter
14. Follow the technical requirements from business_rules.md
15. Include example usage demonstrating all loan types and scenarios"

## What Was Generated:
- Full enterprise-grade implementation with 389 lines of code
- Enum-based type system for type safety
- Configuration class with JSON file support
- Comprehensive input validation with detailed error messages
- Support for 3 loan types with different criteria
- Industry-standard credit score ranges
- Risk category determination (Low, Medium, High)
- Interest rate tiers (Tier 1-4) with actual rates
- Regulatory compliance checking (ECOA, FCRA, TILA)
- Audit trail functionality with timestamps
- Logging capability
- Monthly payment estimation
- Three decision types (Approve, Deny, Refer)
- Detailed criteria breakdown (met vs failed)
- Financial summary with ratios
- Three comprehensive test cases
- Full documentation and docstrings

## Characteristics:
- Enterprise-grade architecture
- Industry compliant
- Type-safe with enums
- Configurable and maintainable
- Audit-ready with logging
- Multi-decision support
- Risk-based pricing
- Regulatory compliance
- Comprehensive validation
- Professional error handling
- Extensible design
- Production-ready code quality