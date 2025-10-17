import streamlit as st
import requests

# -----------------------------
# Config
# -----------------------------
API_URL = "http://127.0.0.1:8000"

st.set_page_config(page_title="finSight-Agent", layout="wide")
st.title("FinSight-Agent — Financial RAG & API Assistant")

# -----------------------------
# Sidebar
# -----------------------------
st.sidebar.header("Select Operation")
operation = st.sidebar.selectbox(
    "Choose",
    ["RAG Query", "Stock Price", "Financial Ratios", "Combined Query"]
)

# -----------------------------
# RAG Query
# -----------------------------
if operation == "RAG Query":
    question = st.text_area("Enter your financial question:", "")
    if st.button("Ask RAG Agent"):
        if question:
            response = requests.post(f"{API_URL}/rag_query", json={"question": question})
            st.subheader("Answer from internal docs:")
            st.write(response.json().get("answer", "No answer found"))

# -----------------------------
# Stock Price
# -----------------------------
elif operation == "Stock Price":
    ticker = st.text_input("Enter Stock Ticker (e.g., JPM):")
    if st.button("Get Stock Price"):
        if ticker:
            response = requests.post(f"{API_URL}/stock_price", json={"ticker": ticker})
            st.subheader(f"Latest price for {ticker}:")
            st.write(response.json().get("price", "N/A"))

# -----------------------------
# Financial Ratios
# -----------------------------
elif operation == "Financial Ratios":
    ticker = st.text_input("Enter Stock Ticker (e.g., JPM):")
    if st.button("Get Financial Ratios"):
        if ticker:
            response = requests.post(f"{API_URL}/financial_ratios", json={"ticker": ticker})
            st.subheader(f"Financial ratios for {ticker}:")
            st.json(response.json().get("ratios", {}))

# -----------------------------
# Combined Query
# -----------------------------
elif operation == "Combined Query":
    question = st.text_area("Enter your question for RAG Agent:", "")
    ticker = st.text_input("Enter Stock Ticker (e.g., JPM):")
    if st.button("Run Combined Query"):
        if question and ticker:
            response = requests.post(f"{API_URL}/combined_query",
                                     json={"question": question, "ticker": ticker})
            data = response.json()
            st.subheader("RAG Answer:")
            st.write(data.get("rag_answer", "N/A"))
            st.subheader(f"Stock Price for {ticker}:")
            st.write(data.get("stock_price", "N/A"))
            st.subheader(f"Financial Ratios for {ticker}:")
            st.json(data.get("financial_ratios", {}))
