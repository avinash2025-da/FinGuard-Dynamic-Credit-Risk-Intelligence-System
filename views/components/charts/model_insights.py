import streamlit as st
import pandas as pd
import joblib
import plotly.express as px


def show_model_insights(df):

    st.header("🤖 Model Insights")

    # -------------------------------------------------------
    # Load Model
    # -------------------------------------------------------

    model = joblib.load("Models/optimized_xgboost_model.pkl")

    # -------------------------------------------------------
    # Load Training Feature Dataset
    # -------------------------------------------------------

    model_df = pd.read_csv("Data/model_feature_set.csv")

    # -------------------------------------------------------
    # Model Information
    # -------------------------------------------------------

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Algorithm", "XGBoost")
        st.metric("Training Records", f"{len(model_df):,}")

    with col2:
        st.metric("Problem Type", "Binary Classification")
        st.metric("Features", model_df.shape[1])

    with col3:
        st.metric("Prediction Target", "SeriousDlqin2yrs")
        st.metric("Scaler", "RobustScaler")

    st.divider()

    # -------------------------------------------------------
    # Feature Importance
    # -------------------------------------------------------

    st.subheader("⭐ Feature Importance")

    feature_importance = pd.DataFrame({
        "Feature": model_df.columns,
        "Importance": model.feature_importances_
    })

    feature_importance = feature_importance.sort_values(
        by="Importance",
        ascending=False
    )

    fig = px.bar(
        feature_importance,
        x="Importance",
        y="Feature",
        orientation="h",
        title="XGBoost Feature Importance",
        text_auto=".3f"
    )

    fig.update_layout(
        height=650,
        yaxis=dict(categoryorder="total ascending")
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.divider()

    # -------------------------------------------------------
    # Feature Importance Table
    # -------------------------------------------------------

    st.subheader("📋 Feature Importance Table")

    st.dataframe(
        feature_importance,
        use_container_width=True,
        hide_index=True
    )