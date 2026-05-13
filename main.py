import streamlit as st
import google.generativeai as genai
import requests
import pandas as pd

# 1. Setup API Keys from Streamlit Secrets
# This section pulls your private keys from the Streamlit 'Secrets' menu
try:
    genai.configure(api_key=st.secrets["GEMINI_API_KEY"])
    FINNHUB_KEY = st.secrets["FINNHUB_API_KEY"]
except Exception as e:
    st.error("Missing API Keys! Go to Settings > Secrets and add GEMINI_API_KEY and FINNHUB_API_KEY")
    st.stop()

# 2. App Interface Configuration
st.set_page_config(page_title="Wikk Logistics Omni-Agent", layout="wide")
st.title("🚛 Wikk Logistics: Omni-Agent")
st.sidebar.title("Navigation")
mode = st.sidebar.radio("Choose Mode:", ["Reliable Researcher", "App Architect", "Market Analyst"])

# --- MODE 1: RELIABLE RESEARCHER ---
if mode == "Reliable Researcher":
    st.header("🔍 Reliable Researcher")
    st.info("Use this to study for your diploma or research trucking regulations.")
    query = st.text_input("What do you need to research?")
    if st.button("Run Research"):
        with st.spinner("Analyzing sources..."):
            model = genai.GenerativeModel('gemini-pro')
            response = model.generate_content(f"Provide a detailed, fact-based report on: {query}. Cite sources where possible.")
            st.markdown(response.text)

# --- MODE 2: APP ARCHITECT ---
elif mode == "App Architect":
    st.header("💻 App Architect")
    st.info("Describe a tool you want to build, and the AI will write the code for you.")
    code_query = st.text_area("Describe the code or tool:")
    if st.button("Generate Code"):
        model = genai.GenerativeModel('gemini-pro')
        response = model.generate_content(f"Write clean Python/Streamlit code for: {code_query}")
        st.code(response.text, language='python')

# --- MODE 3: MARKET ANALYST ---
elif mode == "Market Analyst":
    st.header("📈 Market Analyst")
    st.info("Track prices for Crypto or Stocks (e.g., BTC, TSLA, or UGA for gas prices).")
    symbol = st.text_input("Enter Ticker Symbol:", "BTC").upper()
    if st.button("Get Market Data"):
        url = f"https://finnhub.io/api/v1/quote?symbol={symbol}&token={FINNHUB_KEY}"
        data = requests.get(url).json()
        if data and 'c' in data:
            st.metric(label=f"{symbol} Current Price", value=f"${data['c']}")
            col1, col2 = st.columns(2)
            col1.write(f"**Day High:** ${data['h']}")
            col2.write(f"**Day Low:** ${data['l']}")
        else:
            st.error("Could not find data for that symbol. Check the ticker and your Finnhub key.")