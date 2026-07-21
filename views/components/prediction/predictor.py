import joblib
import pandas as pd


# -------------------------------------------------------
# Load Model & Scaler Once
# -------------------------------------------------------

model = joblib.load("Models/optimized_xgboost_model.pkl")
scaler = joblib.load("Models/robust_scaler.pkl")


# -------------------------------------------------------
# Prediction Function
# -------------------------------------------------------

def predict_credit_risk(customer_data):

    df = pd.DataFrame([customer_data])

    # =====================================================
    # Feature Engineering
    # =====================================================

    # Income Bins

    df["IncomeBin_Low"] = (
        df["MonthlyIncome"] < 4000
    ).astype(int)

    df["IncomeBin_Medium"] = (
        (df["MonthlyIncome"] >= 4000)
        &
        (df["MonthlyIncome"] < 8000)
    ).astype(int)

    df["IncomeBin_High"] = (
        df["MonthlyIncome"] >= 8000
    ).astype(int)


    # Utilization Bins

    df["UtilizationBin_30-60%"] = (
        (df["RevolvingUtilizationOfUnsecuredLines"] >= 0.30)
        &
        (df["RevolvingUtilizationOfUnsecuredLines"] < 0.60)
    ).astype(int)

    df["UtilizationBin_60-90%"] = (
        (df["RevolvingUtilizationOfUnsecuredLines"] >= 0.60)
        &
        (df["RevolvingUtilizationOfUnsecuredLines"] < 0.90)
    ).astype(int)

    df["UtilizationBin_90-100%"] = (
        (df["RevolvingUtilizationOfUnsecuredLines"] >= 0.90)
        &
        (df["RevolvingUtilizationOfUnsecuredLines"] <= 1.00)
    ).astype(int)

    df["UtilizationBin_>100%"] = (
        df["RevolvingUtilizationOfUnsecuredLines"] > 1.00
    ).astype(int)

    # =====================================================
    # Arrange Features
    # =====================================================

    feature_order = [

        "RevolvingUtilizationOfUnsecuredLines",
        "age",
        "NumberOfTime30-59DaysPastDueNotWorse",
        "DebtRatio",
        "MonthlyIncome",
        "NumberOfOpenCreditLinesAndLoans",
        "NumberOfTimes90DaysLate",
        "NumberRealEstateLoansOrLines",
        "NumberOfTime60-89DaysPastDueNotWorse",
        "NumberOfDependents",

        "IncomeBin_Low",
        "IncomeBin_Medium",
        "IncomeBin_High",

        "UtilizationBin_30-60%",
        "UtilizationBin_60-90%",
        "UtilizationBin_90-100%",
        "UtilizationBin_>100%"

    ]

    df = df[feature_order]

    # =====================================================
    # Scale
    # =====================================================

    scaled = scaler.transform(df)

    # =====================================================
    # Predict
    # =====================================================

    probability = model.predict_proba(scaled)[0][1]

    prediction = model.predict(scaled)[0]

    return prediction, probability