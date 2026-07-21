import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# -------------------------------
# Groq Configuration
# -------------------------------

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GROQ_MODEL = os.getenv("GROQ_MODEL")

# -------------------------------
# LLM Configuration
# -------------------------------

TEMPERATURE = 0.3
MAX_TOKENS = 500