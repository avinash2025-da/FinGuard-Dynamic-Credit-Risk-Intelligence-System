import streamlit as st
import pandas as pd
from views.components.kpi_cards import show_kpi_cards
from views.components.filters import apply_filters
from views.components.charts.credit_risk import show_credit_risk_charts
from views.components.charts.financial import show_financial_charts
from views.components.charts.risk import show_risk_charts
from views.components.charts.correlation import show_correlation_charts
from views.components.charts.model_insights import show_model_insights
from utils.loader import load_data
# ==========================================================
# LOAD DATA
# ==========================================================

'''@st.cache_data
def load_data():
    
    """
    Load the dataset only once and cache it.
    """
    try:
        df = pd.read_csv("Data/final_feature_set.csv")
        return df

    except FileNotFoundError:
        st.error("❌ Dataset not found.")
        st.stop()'''


# ==========================================================
# DASHBOARD
# ==========================================================

def show_dashboard():

    # Load Dataset
    df = load_data()
    filtered_df = apply_filters(df)
    

    # ------------------------------------------------------
    # PAGE HEADER
    # ------------------------------------------------------

    st.title("FinGuard Dashboard")
    st.caption("AI-Powered Dynamic Credit Risk Intelligence System")

    st.divider()
    show_kpi_cards(filtered_df)
    show_credit_risk_charts(filtered_df)
    show_financial_charts(filtered_df)
    show_risk_charts(filtered_df)
    show_correlation_charts(filtered_df)
    show_model_insights(filtered_df)
    #show_data_explorer(filtered_df)

    # ------------------------------------------------------
    # SIDEBAR
    # ------------------------------------------------------

    st.sidebar.header("Dashboard Filters")
    st.sidebar.success("Dataset Loaded Successfully")

    

    # ------------------------------------------------------
    # COLUMN INFORMATION
    # ------------------------------------------------------

    st.subheader("📑 Dataset Information")

    info = pd.DataFrame({
        "Column": df.columns,
        "Data Type": df.dtypes.astype(str)
    })

    st.dataframe(
        info,
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    # ------------------------------------------------------
    # DATA PREVIEW
    # ------------------------------------------------------

    st.subheader("📋 Dataset Preview")

    rows = st.slider(
        "Number of rows",
        5,
        50,
        10
    )

    st.dataframe(
        filtered_df.head(rows),
        use_container_width=True
    )

    st.divider()

    # ------------------------------------------------------
    # DATA SUMMARY
    # ------------------------------------------------------

    st.subheader("📊 Statistical Summary")

    st.dataframe(
        filtered_df.describe(),
        use_container_width=True
    )

    st.divider()

    # ------------------------------------------------------
    # DOWNLOAD BUTTON
    # ------------------------------------------------------

    st.download_button(
        "⬇ Download Dataset",
        filtered_df.to_csv(index=False),
        file_name="final_feature_set.csv",
        mime="text/csv"
    )

    st.divider()

    st.caption("© FinGuard | AI Powered Credit Risk Intelligence System")

    

 