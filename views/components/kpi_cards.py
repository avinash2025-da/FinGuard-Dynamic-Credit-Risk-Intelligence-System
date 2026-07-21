import streamlit as st


def show_kpi_cards(df):
    """
    Display Executive KPI Cards
    """

    # ===============================
    # Calculate KPIs
    # ===============================

    total_customers = len(df)

    total_defaults = df["SeriousDlqin2yrs"].sum()

    default_rate = (total_defaults / total_customers) * 100

    avg_income = df["MonthlyIncome"].mean()

    avg_debt_ratio = df["DebtRatio"].mean()

    avg_age = df["age"].mean()

    # ===============================
    # KPI Title
    # ===============================

    st.subheader("📈 Executive Overview")

    col1, col2, col3 = st.columns(3)

    col4, col5, col6 = st.columns(3)

    # ===============================
    # Row 1
    # ===============================

    with col1:
        st.metric(
            "👥 Total Customers",
            f"{total_customers:,}"
        )

    with col2:
        st.metric(
            "⚠️ Total Defaults",
            f"{int(total_defaults):,}"
        )

    with col3:
        st.metric(
            "📉 Default Rate",
            f"{default_rate:.2f}%"
        )

    # ===============================
    # Row 2
    # ===============================

    with col4:
        st.metric(
            "💰 Avg Monthly Income",
            f"${avg_income:,.0f}"
        )

    with col5:
        st.metric(
            "📊 Avg Debt Ratio",
            f"{avg_debt_ratio:.2f}"
        )

    with col6:
        st.metric(
            "👤 Avg Age",
            f"{avg_age:.1f}"
        )

    st.divider()