import os
from dotenv import load_dotenv

load_dotenv()

try:
    import streamlit as st

    GROQ_API_KEY = st.secrets.get("GROQ_API_KEY", os.getenv("GROQ_API_KEY"))
    GROQ_MODEL = st.secrets.get("GROQ_MODEL", os.getenv("GROQ_MODEL"))
except Exception:
    GROQ_API_KEY = os.getenv("GROQ_API_KEY")
    GROQ_MODEL = os.getenv("GROQ_MODEL")

TEMPERATURE = 0.3
MAX_TOKENS = 500
