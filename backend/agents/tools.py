# backend/agents/tools.py
import yfinance as yf
import requests
from backend.utils.settings import settings

def fetch_stock_price(ticker: str):
    """
    Fetch latest stock price using Yahoo Finance
    """
    data = yf.Ticker(ticker).history(period="1d")
    if data.empty:
        return None
    latest = data['Close'].iloc[-1]
    return latest

def fetch_financial_ratios(symbol: str):
    """
    Fetch key financial ratios from AlphaVantage API
    """
    base_url = "https://www.alphavantage.co/query"
    params = {
        "function": "OVERVIEW",
        "symbol": symbol,
        "apikey": settings.alphavantage_api_key
    }
    response = requests.get(base_url, params=params)
    if response.status_code == 200:
        return response.json()
    else:
        return None
