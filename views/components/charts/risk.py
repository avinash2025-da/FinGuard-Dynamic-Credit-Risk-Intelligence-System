import streamlit as st
import plotly.express as px
import pandas as pd


def show_risk_charts(df):

    st.subheader("⚠️ Risk Analytics")
    fig = px.histogram(
            df,
            x="DelinquencyIntensityScore",
            nbins=30,
            title="Delinquency Intensity Score Distribution"
        )

    fig.update_layout(
        height=420,
        xaxis_title="Delinquency Score",
        yaxis_title="Customers"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )
    age_default = (
        df.groupby("AgeGroup")["SeriousDlqin2yrs"]
        .mean()
        .reset_index()
    )

    age_default["SeriousDlqin2yrs"] *= 100

    fig = px.bar(
        age_default,
        x="AgeGroup",
        y="SeriousDlqin2yrs",
        text_auto=".1f",
        title="Default Rate by Age Group (%)"
    )

    fig.update_layout(
        height=420,
        yaxis_title="Default Rate (%)",
        xaxis_title=""
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )
    income_default = (
        df.groupby("IncomeTier")["SeriousDlqin2yrs"]
        .mean()
        .reset_index()
    )

    income_default["SeriousDlqin2yrs"] *= 100

    fig = px.bar(
        income_default,
        x="IncomeTier",
        y="SeriousDlqin2yrs",
        text_auto=".1f",
        title="Default Rate by Income Tier (%)"
    )

    fig.update_layout(
        height=420,
        yaxis_title="Default Rate (%)",
        xaxis_title=""
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )
    debt = (
        df.groupby("IncomeTier")["DebtRatio"]
        .mean()
        .reset_index()
    )

    fig = px.bar(
        debt,
        x="IncomeTier",
        y="DebtRatio",
        text_auto=".2f",
        title="Average Debt Ratio by Income Tier"
    )

    fig.update_layout(
        height=420,
        xaxis_title="",
        yaxis_title="Average Debt Ratio"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.divider()