import streamlit as st
from utils.loader import load_data
from views.dashboard import show_dashboard
from views.prediction import show_prediction
from views.components.data_explorer import show_data_explorer
# ---------------------------------------------------
# PAGE CONFIGURATION
# ---------------------------------------------------
st.set_page_config(
    page_title="FinGuard",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------------------------------------------
# MAIN TITLE
# ---------------------------------------------------
st.title("🛡️ FinGuard")
st.caption("new app")

st.divider()

# ---------------------------------------------------
# SIDEBAR
# ---------------------------------------------------
st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Go to",
    [
        "📊 Dashboard",
        "📂 Data Explorer",
        "🔮 Prediction"
    ]
)

# ---------------------------------------------------
# PAGE NAVIGATION
# ---------------------------------------------------
if page == "📊 Dashboard":
    show_dashboard()

elif page == "📂 Data Explorer":
    df = load_data()
    show_data_explorer(df)

elif page == "🔮 Prediction":
    show_prediction()