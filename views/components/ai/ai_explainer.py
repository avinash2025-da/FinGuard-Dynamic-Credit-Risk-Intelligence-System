from views.components.ai.prompt_builder import build_credit_risk_prompt
from views.components.ai.llm_client import llm_client


def generate_ai_analysis(customer_data, prediction_result):
    """
    Generates an AI explanation for the customer's credit risk.
    """

    try:

        prompt = build_credit_risk_prompt(
            customer_data=customer_data,
            prediction=prediction_result["prediction"],
            probability=prediction_result["probability"],
            risk_level=prediction_result["risk_level"],
            business_decision=prediction_result["business_decision"],
        )

        response = llm_client.generate_response(prompt)

        return response

    except Exception as e:

        return (
            "Unable to generate AI analysis.\n\n"
            f"Reason: {str(e)}"
        )