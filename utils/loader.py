import streamlit as st
import pandas as pd
import joblib


# ==========================================================
# LOAD DATASET
# ==========================================================

@st.cache_data
def load_data():
    """
    Load processed dataset.
    """
    return pd.read_csv("Data/final_feature_set.csv")


# ==========================================================
# LOAD MODEL
# ==========================================================

@st.cache_resource
def load_model():
    """
    Load trained XGBoost model.
    """
    return joblib.load("Models/optimized_xgboost_model.pkl")


# ==========================================================
# LOAD SCALER
# ==========================================================

@st.cache_resource
def load_scaler():
    """
    Load RobustScaler.
    """
    return joblib.load("Models/robust_scaler.pkl")