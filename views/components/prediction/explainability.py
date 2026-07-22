import streamlit as st


def show_explainability(customer_data, prediction_result):
    """
    Displays the key factors influencing the prediction.
    """

    st.divider()

    st.subheader("🔍 Prediction Explainability")

    st.caption(
        "The following factors likely influenced the model's credit risk assessment."
    )

    positive_factors = []
    negative_factors = []

    # -----------------------------
    # Positive Factors
    # -----------------------------

    if customer_data["MonthlyIncome"] >= 5000:
        positive_factors.append(
            "💰 Stable monthly income improves repayment capability."
        )

    if customer_data["DebtRatio"] <= 0.40:
        positive_factors.append(
            "✅ Healthy debt ratio indicates manageable debt."
        )

    if customer_data["RevolvingUtilizationOfUnsecuredLines"] <= 0.30:
        positive_factors.append(
            "📉 Low credit utilization reflects responsible credit usage."
        )

    if customer_data["NumberOfTimes90DaysLate"] == 0:
        positive_factors.append(
            "🟢 No history of severe (90+ days) payment delinquency."
        )

    # -----------------------------
    # Negative Factors
    # -----------------------------

    if customer_data["DebtRatio"] > 0.50:
        negative_factors.append(
            "📈 High debt ratio increases financial risk."
        )

    if customer_data["RevolvingUtilizationOfUnsecuredLines"] > 0.70:
        negative_factors.append(
            "⚠ High revolving credit utilization."
        )

    if customer_data["NumberOfTime30-59DaysPastDueNotWorse"] > 0:
        negative_factors.append(
            "⏰ Previous 30–59 day late payments."
        )

    if customer_data["NumberOfTime60-89DaysPastDueNotWorse"] > 0:
        negative_factors.append(
            "⚠ Previous 60–89 day late payments."
        )

    if customer_data["NumberOfTimes90DaysLate"] > 0:
        negative_factors.append(
            "🚨 History of 90+ day late payments."
        )

    # -----------------------------
    # Display
    # -----------------------------

    col1, col2 = st.columns(2)

    with col1:

        st.success("Positive Factors")

        if positive_factors:
            for factor in positive_factors:
                st.write(factor)
        else:
            st.write("No significant positive factors identified.")

    with col2:

        st.error("Risk Factors")

        if negative_factors:
            for factor in negative_factors:
                st.write(factor)
        else:
            st.write("No major risk factors identified.")

    # -----------------------------
    # Overall Interpretation
    # -----------------------------

    st.info(
        f"""
### Overall Interpretation

The customer is classified as **{prediction_result['risk_level']} Risk**.

The prediction is primarily influenced by the customer's
credit behavior, debt obligations, repayment history,
and overall financial profile.
"""
    )