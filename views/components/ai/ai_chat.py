from views.components.ai.llm_client import llm_client


def generate_chat_response(
    customer_data,
    prediction_result,
    chat_history,
    user_question,
):
    """
    Generates an AI response based on:

    1. Customer information
    2. Prediction result
    3. Previous conversation
    4. Current user question
    """

    # ==========================
    # Build conversation history
    # ==========================

    history_text = ""

    for message in chat_history:

        history_text += (
            f"{message['role'].capitalize()}: "
            f"{message['content']}\n"
        )

    # ==========================
    # Build prompt
    # ==========================

    prompt = f"""
You are FinGuard's AI Credit Risk Assistant.

You are helping users understand their credit risk prediction.

==================================================
CUSTOMER PROFILE
==================================================

{customer_data}

==================================================
PREDICTION RESULT
==================================================

{prediction_result}

==================================================
PREVIOUS CONVERSATION
==================================================

{history_text}

==================================================
CURRENT USER QUESTION
==================================================

{user_question}

==================================================
INSTRUCTIONS
==================================================

- Answer only using the available customer information.
- Answer only using the prediction results.
- Use previous conversation whenever it helps.
- Never invent customer information.
- Explain financial concepts in simple language.
- Keep answers professional.
- If the answer cannot be determined from the available information,
  clearly say so.
"""

    # ==========================
    # Generate response
    # ==========================

    response = llm_client.generate_response(prompt)

    return response