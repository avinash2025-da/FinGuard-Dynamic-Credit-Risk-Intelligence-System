import streamlit as st
import plotly.express as px

def show_financial_charts(df):
    # ======================================================
    # Financial Analytics
    # ======================================================

    st.subheader("💰 Financial Analytics")

    col1, col2 = st.columns(2)

    with col1:

        fig = px.histogram(
            df,
            x="MonthlyIncome",
            nbins=40,
            title="Monthly Income Distribution"
        )

        fig.update_layout(
            height=420,
            xaxis_title="Monthly Income",
            yaxis_title="Number of Customers"
        )

        st.plotly_chart(fig, use_container_width=True)
    with col2:

        fig = px.histogram(
            df,
            x="DebtRatio",
            nbins=40,
            title="Debt Ratio Distribution"
        )

        fig.update_layout(
            height=420,
            xaxis_title="Debt Ratio",
            yaxis_title="Number of Customers"
        )

        st.plotly_chart(fig, use_container_width=True)

    st.divider()
    fig = px.histogram(
    df,
    x="RevolvingUtilizationOfUnsecuredLines",
    nbins=40,
    title="Revolving Credit Utilization"
    )

    fig.update_layout(
        height=450,
        xaxis_title="Credit Utilization",
        yaxis_title="Number of Customers"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.divider()
