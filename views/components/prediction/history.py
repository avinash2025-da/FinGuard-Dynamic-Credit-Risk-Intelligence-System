import streamlit as st
import pandas as pd
from datetime import datetime


def initialize_prediction_history():
    """Initialize prediction history."""
    if "prediction_history" not in st.session_state:
        st.session_state.prediction_history = []


def add_prediction(customer_data, prediction_result):
    """Add a new prediction to history."""

    record = {
        "Time": datetime.now().strftime("%H:%M:%S"),
        "Age": customer_data["age"],
        "Income": customer_data["MonthlyIncome"],
        "Risk": prediction_result["risk_level"],
        "Probability": f"{prediction_result['probability']:.2f}%",
        "Decision": prediction_result["business_decision"],
    }

    st.session_state.prediction_history.append(record)


def show_prediction_history():
    """Display prediction history."""

    st.divider()
    st.subheader("📜 Prediction History")

    if len(st.session_state.prediction_history) == 0:
        st.info("No predictions available.")
        return

    df = pd.DataFrame(st.session_state.prediction_history)

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True,
    )

    if st.button("🗑 Clear Prediction History"):
        st.session_state.prediction_history = []
        st.rerun()