import streamlit as st
import pandas as pd
import plotly.express as px

def show_correlation_charts(df):

    st.subheader("📈 Correlation Analytics")

    numeric_df = df.select_dtypes(include=["number"])
    corr_matrix = numeric_df.corr()

    fig = px.imshow(
    corr_matrix,
    text_auto=".2f",
    aspect="auto",
    color_continuous_scale="RdBu_r",
    title="Feature Correlation Heatmap"
    )

    fig.update_layout(
        height=700
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )
    st.divider()

    st.subheader("🎯 Correlation with Default")

    target_corr = (
    corr_matrix["SeriousDlqin2yrs"]
    .sort_values(ascending=False)
    .drop("SeriousDlqin2yrs")
    )
    target_df = target_corr.reset_index()

    target_df.columns = [
        "Feature",
        "Correlation"
    ]

    fig = px.bar(
    target_df,
    x="Correlation",
    y="Feature",
    orientation="h",
    color="Correlation",
    color_continuous_scale="RdBu_r",
    title="Feature Correlation with Default"
    )

    fig.update_layout(
        height=600,
        yaxis=dict(categoryorder="total ascending")
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )
    st.subheader("💡 Business Insights")
    top_positive = target_df.sort_values(
    "Correlation",
    ascending=False
    ).head(5)

    top_negative = target_df.sort_values(
        "Correlation"
    ).head(5)

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### 🔴 Highest Positive Correlations")
        st.dataframe(
            top_positive,
            use_container_width=True,
            hide_index=True
        )
    with col2:
        st.markdown("### 🟢 Highest Negative Correlations")
        st.dataframe(
            top_negative,
            use_container_width=True,
            hide_index=True
        )
    st.divider()