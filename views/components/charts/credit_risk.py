import streamlit as st
import plotly.express as px

def show_credit_risk_charts(df):

    st.subheader("📊 Credit Risk Analytics")

    col1, col2 = st.columns(2)

    # ======================================================
    # Chart 1 : Default Distribution
    # ======================================================

    with col1:

        default_counts = (
            df["SeriousDlqin2yrs"]
            .value_counts()
            .rename(index={
                0: "Non-Default",
                1: "Default"
            })
        )

        fig = px.pie(
            values=default_counts.values,
            names=default_counts.index,
            title="Default vs Non-Default Customers",
            hole=0.45
        )

        fig.update_layout(
            height=420,
            legend_title=""
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )
    # ======================================================
    # Chart 2 : Income Tier Distribution
    # ======================================================

    with col2:

        income = (
            df["IncomeTier"]
            .value_counts()
            .reset_index()
        )

        income.columns = ["Income Tier", "Customers"]

        fig = px.bar(
            income,
            x="Income Tier",
            y="Customers",
            title="Income Tier Distribution",
            text_auto=True
        )

        fig.update_layout(
            height=420,
            xaxis_title="",
            yaxis_title="Customers"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    st.divider()
    # ======================================================
    # Chart 3 : Age Group Distribution
    # ======================================================

    age = (
        df["AgeGroup"]
        .value_counts()
        .reset_index()
    )

    age.columns = ["Age Group", "Customers"]

    fig = px.bar(
        age,
        x="Age Group",
        y="Customers",
        title="Age Group Distribution",
        text_auto=True
    )

    fig.update_layout(
        height=450,
        xaxis_title="",
        yaxis_title="Customers"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.divider()

