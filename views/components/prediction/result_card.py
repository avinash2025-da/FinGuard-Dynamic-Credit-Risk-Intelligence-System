import streamlit as st
from views.components.prediction.gauge_chart import show_gauge


def show_result(prediction, probability):

    st.divider()

    st.subheader("🎯 Prediction Result")

    # Store original probability (0-1)
    raw_probability = probability

    # Display Gauge Chart
    show_gauge(raw_probability)

    # Convert probability to percentage
    probability = raw_probability * 100

    # Calculate Credit Score
    risk_score = 100 - probability

    # -------------------------------
    # Risk Assessment
    # -------------------------------

    if probability < 30:

        risk_level = "Low"

        st.success("🟢 LOW RISK")

        decision = "✅ APPROVE"

        recommendation = """
### Recommendation

• Customer has a low probability of default.

• Loan can be approved under standard lending policies.

• Continue routine monitoring.
"""

    elif probability < 70:

        risk_level = "Medium"

        st.warning("🟡 MEDIUM RISK")

        decision = "🟡 MANUAL REVIEW"

        recommendation = """
### Recommendation

• Customer presents a moderate level of credit risk.

• Perform additional document verification.

• Review income stability before approval.
"""

    else:

        risk_level = "High"

        st.error("🔴 HIGH RISK")

        decision = "❌ REJECT"

        recommendation = """
### Recommendation

• Customer has a high probability of default.

• Reject the application or request additional collateral.

• Senior credit officer review is advised.
"""

    # -------------------------------
    # Metrics
    # -------------------------------

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            "Default Probability",
            f"{probability:.2f}%"
        )

    with col2:
        st.metric(
            "Credit Risk Score",
            f"{risk_score:.2f}/100"
        )

    st.metric(
        "Business Decision",
        decision
    )

    st.info(recommendation)

    # -------------------------------
    # Return values for AI Module
    # -------------------------------

    return {
        "prediction": prediction,
        "probability": probability,
        "risk_score": risk_score,
        "risk_level": risk_level,
        "business_decision": decision
    }