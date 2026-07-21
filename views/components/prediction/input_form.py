import streamlit as st


def show_input_form():

    st.subheader("📝 Customer Information")

    with st.form("prediction_form"):

        col1, col2 = st.columns(2)

        with col1:

            age = st.number_input(
                "Age",
                min_value=18,
                max_value=120,
                value=35
            )

            monthly_income = st.number_input(
                "Monthly Income",
                min_value=0,
                value=5000
            )

            debt_ratio = st.number_input(
                "Debt Ratio",
                min_value=0.0,
                value=0.50,
                format="%.4f"
            )

            revolving_utilization = st.number_input(
                "Revolving Utilization Of Unsecured Lines",
                min_value=0.0,
                value=0.30,
                format="%.4f"
            )

            open_credit_lines = st.number_input(
                "Number Of Open Credit Lines And Loans",
                min_value=0,
                value=8
            )

        with col2:

            late30 = st.number_input(
                "Number Of Time 30-59 Days Past Due",
                min_value=0,
                value=0
            )

            late60 = st.number_input(
                "Number Of Time 60-89 Days Past Due",
                min_value=0,
                value=0
            )

            late90 = st.number_input(
                "Number Of Times 90 Days Late",
                min_value=0,
                value=0
            )

            real_estate = st.number_input(
                "Number Of Real Estate Loans Or Lines",
                min_value=0,
                value=1
            )

            dependents = st.number_input(
                "Number Of Dependents",
                min_value=0,
                value=1
            )

        submitted = st.form_submit_button(
            "🔍 Predict Credit Risk",
            use_container_width=True
        )

    if submitted:

        customer_data = {

            "RevolvingUtilizationOfUnsecuredLines": revolving_utilization,
            "age": age,
            "DebtRatio": debt_ratio,
            "MonthlyIncome": monthly_income,
            "NumberOfOpenCreditLinesAndLoans": open_credit_lines,
            "NumberOfTime30-59DaysPastDueNotWorse": late30,
            "NumberOfTime60-89DaysPastDueNotWorse": late60,
            "NumberOfTimes90DaysLate": late90,
            "NumberRealEstateLoansOrLines": real_estate,
            "NumberOfDependents": dependents

        }

        return customer_data

    return None