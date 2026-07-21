def build_credit_risk_prompt(
    customer_data,
    prediction,
    probability,
    risk_level,
    business_decision
):
    """
    Creates a structured prompt for the LLM.
    """

    prompt = f"""
You are a Senior Credit Risk Analyst working for FinGuard,
an AI-powered financial risk assessment platform.

Your task is to analyze the following customer profile and
explain the machine learning prediction in professional,
simple, and business-friendly language.

==============================
CUSTOMER PROFILE
==============================

Age: {customer_data['age']}

Monthly Income: {customer_data['MonthlyIncome']}

Debt Ratio: {customer_data['DebtRatio']}

Credit Utilization:
{customer_data['RevolvingUtilizationOfUnsecuredLines']}

Open Credit Lines:
{customer_data['NumberOfOpenCreditLinesAndLoans']}

30-59 Days Late:
{customer_data['NumberOfTime30-59DaysPastDueNotWorse']}

60-89 Days Late:
{customer_data['NumberOfTime60-89DaysPastDueNotWorse']}

90+ Days Late:
{customer_data['NumberOfTimes90DaysLate']}

Real Estate Loans:
{customer_data['NumberRealEstateLoansOrLines']}

Dependents:
{customer_data['NumberOfDependents']}

==============================
MODEL PREDICTION
==============================

Prediction:
{"Default" if prediction == 1 else "No Default"}

Default Probability:
{probability:.2f}%

Risk Level:
{risk_level}

Business Decision:
{business_decision}

==============================
YOUR TASK
==============================

Generate a professional credit assessment report.

Include the following sections:

1. Executive Summary

2. Key Risk Factors

3. Positive Financial Indicators

4. Business Interpretation

5. Lending Recommendation

Rules:

- Maximum 250 words.
- Professional tone.
- Do not mention machine learning algorithms.
- Do not invent customer information.
- Base your explanation only on the provided data.
"""

    return prompt