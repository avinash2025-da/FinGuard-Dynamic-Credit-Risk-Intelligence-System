import streamlit as st
import pandas as pd


def show_data_explorer(df):

    # ==========================================================
    # PAGE HEADER
    # ==========================================================

    st.title("📂 Data Explorer")
    st.caption(
        "Explore the processed credit risk dataset used by FinGuard."
    )

    st.divider()

    # ==========================================================
    # DATASET OVERVIEW
    # ==========================================================

    st.subheader("📊 Dataset Overview")

    total_records = len(df)
    total_features = df.shape[1]
    numeric_features = df.select_dtypes(include="number").shape[1]
    categorical_features = df.select_dtypes(exclude="number").shape[1]

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Records", f"{total_records:,}")
    col2.metric("Total Features", total_features)
    col3.metric("Numeric Features", numeric_features)
    col4.metric("Categorical Features", categorical_features)

    st.divider()

    # ==========================================================
    # FEATURE SEARCH
    # ==========================================================

    st.subheader("🔍 Feature Search")

    search = st.text_input(
        "Search for a feature",
        placeholder="Example: income"
    )

    if search:

        filtered_columns = [
            col for col in df.columns
            if search.lower() in col.lower()
        ]

        if filtered_columns:

            st.success("Matching Features")

            st.write(filtered_columns)

        else:

            st.warning("No matching feature found.")

    st.divider()

    # ==========================================================
    # DATASET INFORMATION
    # ==========================================================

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

    # ==========================================================
    # MISSING VALUES
    # ==========================================================

    st.subheader("❗ Missing Values")

    missing = pd.DataFrame({

        "Feature": df.columns,

        "Missing Values": df.isnull().sum().values,

        "Missing %": (
            df.isnull().mean() * 100
        ).round(2).values

    })

    st.dataframe(
        missing,
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    # ==========================================================
    # DATASET PREVIEW
    # ==========================================================

    st.subheader("📋 Dataset Preview")

    rows = st.slider(
        "Number of rows",
        min_value=5,
        max_value=100,
        value=10
    )

    st.dataframe(
        df.head(rows),
        use_container_width=True
    )

    st.divider()

    # ==========================================================
    # COLUMN PROFILE
    # ==========================================================

    st.subheader("📌 Column Profile")

    selected_column = st.selectbox(

        "Select Feature",

        df.columns

    )

    st.write(f"### {selected_column}")

    st.write("**Data Type:**", df[selected_column].dtype)

    st.write("**Unique Values:**", df[selected_column].nunique())

    st.write("**Missing Values:**", df[selected_column].isnull().sum())

    if pd.api.types.is_numeric_dtype(df[selected_column]):

        col1, col2 = st.columns(2)

        col1.metric(
            "Minimum",
            round(df[selected_column].min(), 2)
        )

        col2.metric(
            "Maximum",
            round(df[selected_column].max(), 2)
        )

        col3, col4 = st.columns(2)

        col3.metric(
            "Mean",
            round(df[selected_column].mean(), 2)
        )

        col4.metric(
            "Median",
            round(df[selected_column].median(), 2)
        )

    st.divider()

    # ==========================================================
    # STATISTICAL SUMMARY
    # ==========================================================

    st.subheader("📈 Statistical Summary")

    st.dataframe(

        df.describe(),

        use_container_width=True

    )

    st.divider()

    # ==========================================================
    # DOWNLOAD DATASET
    # ==========================================================

    st.subheader("⬇ Download Dataset")

    st.download_button(

        label="Download CSV",

        data=df.to_csv(index=False),

        file_name="final_feature_set.csv",

        mime="text/csv"

    )

    st.divider()

    st.caption("© FinGuard | AI-Powered Credit Risk Intelligence System")