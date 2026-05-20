import os
import sys
from dotenv import load_dotenv

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
MODEL_NAME = os.getenv("MODEL_NAME")
DB_NAME = os.getenv("DB_NAME")

if not GEMINI_API_KEY:
    st.error("❌ Configuration Error: GEMINI_API_KEY is missing!")
    st.info("Please add your key to a `.env` file locally or inside Streamlit's Secrets panel on the cloud.")
    st.stop()
    sys.exit(1)