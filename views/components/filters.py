import streamlit as st


def apply_filters(df):

    st.sidebar.header("📌 Dashboard Filters")

    # ----------------------------
    # Target Filter
    # ----------------------------

    target = st.sidebar.multiselect(
        "Default Status",
        options=df["SeriousDlqin2yrs"].unique(),
        default=df["SeriousDlqin2yrs"].unique()
    )

    # ----------------------------
    # Age Group
    # ----------------------------

    age_group = st.sidebar.multiselect(
        "Age Group",
        options=sorted(df["AgeGroup"].unique()),
        default=sorted(df["AgeGroup"].unique())
    )

    # ----------------------------
    # Income Tier
    # ----------------------------

    income = st.sidebar.multiselect(
        "Income Tier",
        options=sorted(df["IncomeTier"].unique()),
        default=sorted(df["IncomeTier"].unique())
    )

    # ----------------------------
    # Monthly Income
    # ----------------------------

    income_range = st.sidebar.slider(
        "Monthly Income",
        int(df["MonthlyIncome"].min()),
        int(df["MonthlyIncome"].max()),
        (
            int(df["MonthlyIncome"].min()),
            int(df["MonthlyIncome"].max())
        )
    )

    # ----------------------------
    # Age
    # ----------------------------

    age = st.sidebar.slider(
        "Age",
        int(df["age"].min()),
        int(df["age"].max()),
        (
            int(df["age"].min()),
            int(df["age"].max())
        )
    )

    # ----------------------------
    # Apply Filters
    # ----------------------------

    filtered_df = df[
        (df["SeriousDlqin2yrs"].isin(target))
        &
        (df["AgeGroup"].isin(age_group))
        &
        (df["IncomeTier"].isin(income))
        &
        (df["MonthlyIncome"].between(income_range[0], income_range[1]))
        &
        (df["age"].between(age[0], age[1]))
    ]

    return filtered_df