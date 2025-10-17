# backend/data/download_data.py
"""
Data collection module for finSight-agent.
Fetches financial time-series data and ratios for major banks.
"""

import os
import time
import requests
import pandas as pd
import yfinance as yf# type: ignore
from backend.utils.settings import settings

# Ensure data directories exist
os.makedirs(settings.sample_reports_dir, exist_ok=True)

# --------------------------------------
# 1️⃣ Fetch stock market data from Yahoo Finance
# --------------------------------------
def fetch_stock_data(tickers=["JPM", "GS", "C"], start="2020-01-01", end="2024-12-31"):
    """
    Downloads daily OHLCV data for given tickers.
    """
    for ticker in tickers:
        print(f"📈 Downloading market data for {ticker}...")
        data = yf.download(ticker, start=start, end=end)
        file_path = os.path.join(settings.sample_reports_dir, f"{ticker}_stock_data.csv")
        data.to_csv(file_path)
        print(f"✅ Saved: {file_path}")


# --------------------------------------
# 2️⃣ Fetch financial ratios from AlphaVantage
# --------------------------------------
def fetch_financial_ratios(symbols=["JPM", "GS", "C"]):
    """
    Fetches key financial ratios from AlphaVantage API.
    (Free tier allows 5 calls/minute)
    """
    base_url = "https://www.alphavantage.co/query"
    api_key = settings.alphavantage_api_key

    if not api_key:
        print("⚠️ AlphaVantage API key not found in .env — skipping ratio fetch.")
        return

    ratios_dir = os.path.join(settings.sample_reports_dir, "financial_ratios")
    os.makedirs(ratios_dir, exist_ok=True)

    for symbol in symbols:
        print(f"📊 Fetching ratios for {symbol}...")
        params = {
            "function": "OVERVIEW",
            "symbol": symbol,
            "apikey": api_key
        }
        response = requests.get(base_url, params=params)

        if response.status_code == 200:
            data = response.json()
            df = pd.DataFrame([data])
            file_path = os.path.join(ratios_dir, f"{symbol}_ratios.csv")
            df.to_csv(file_path, index=False)
            print(f"✅ Saved: {file_path}")
        else:
            print(f"❌ Failed to fetch ratios for {symbol}. HTTP {response.status_code}")
        
        # Rate limit (AlphaVantage free tier)
        time.sleep(12)


# --------------------------------------
# 3️⃣ Run both collectors
# --------------------------------------
if __name__ == "__main__":
    print("🚀 Starting data collection for finSight-agent...")
    fetch_stock_data()
    fetch_financial_ratios()
    print("✅ Dataset preparation complete. All data saved under:", settings.sample_reports_dir)
