import streamlit as st
import requests
import pandas as pd
import yfinance as yf
import time

# ----------------------------
# Global data storage for chart history
# ----------------------------
if "crypto_history" not in st.session_state:
    st.session_state.crypto_history = pd.DataFrame()
if "stock_history" not in st.session_state:
    st.session_state.stock_history = pd.DataFrame()

# ----------------------------
# Fetch crypto prices
# ----------------------------
def get_crypto_prices(crypto_ids):
    try:
        url = "https://api.coingecko.com/api/v3/coins/markets"
        params = {"vs_currency": "usd", "ids": ",".join(crypto_ids)}
        response = requests.get(url, params=params)
        response.raise_for_status()
        data = response.json()
        df = pd.DataFrame(data)[["id", "symbol", "current_price", "market_cap", "total_volume"]]
        df["timestamp"] = pd.Timestamp.now()
        return df
    except Exception as e:
        st.error(f"Error fetching crypto prices: {e}")
        return pd.DataFrame()

# ----------------------------
# Fetch stock prices using yfinance
# ----------------------------
def get_stock_prices(tickers):
    results = []
    for ticker in tickers:
        try:
            data = yf.Ticker(ticker)
            hist = data.history(period="1d")
            if not hist.empty:
                price = hist["Close"].iloc[-1]
                results.append({
                    "symbol": ticker,
                    "price": price,
                    "timestamp": pd.Timestamp.now()
                })
            else:
                st.warning(f"No data for {ticker}")
        except Exception as e:
            st.error(f"Error fetching {ticker}: {e}")
    return pd.DataFrame(results)

# ----------------------------
# Streamlit App UI
# ----------------------------
st.set_page_config(page_title="Crypto & Stock Dashboard", layout="wide")

st.title("📊 Real-Time Crypto & Stock Dashboard")
st.write("Track live cryptocurrency & stock prices with interactive charts.")

# User input
crypto_input = st.text_input(
    "Enter cryptocurrency IDs (comma separated, e.g. bitcoin,ethereum,cardano):",
    "bitcoin,ethereum,cardano"
)
stock_input = st.text_input(
    "Enter stock tickers (comma separated, e.g. AAPL,GOOGL,TSLA):",
    "AAPL,GOOGL,TSLA"
)

crypto_list = [c.strip() for c in crypto_input.split(",") if c.strip()]
stock_list = [s.strip().upper() for s in stock_input.split(",") if s.strip()]

# ----------------------------
# Fetch and store crypto data
# ----------------------------
crypto_df = get_crypto_prices(crypto_list)
if not crypto_df.empty:
    st.subheader("💰 Cryptocurrency Prices")
    st.dataframe(crypto_df)
    # Store history
    st.session_state.crypto_history = pd.concat([st.session_state.crypto_history, crypto_df])
    # Line chart for crypto prices
    crypto_chart = st.session_state.crypto_history.pivot(index="timestamp", columns="id", values="current_price")
    st.line_chart(crypto_chart)

# ----------------------------
# Fetch and store stock data
# ----------------------------
stock_df = get_stock_prices(stock_list)
if not stock_df.empty:
    st.subheader("📈 Stock Prices")
    st.dataframe(stock_df)
    # Store history
    st.session_state.stock_history = pd.concat([st.session_state.stock_history, stock_df])
    # Bar chart for latest stock prices
    latest_stock = stock_df.set_index("symbol")["price"]
    st.bar_chart(latest_stock)

# ----------------------------
# Auto-refresh fallback
# ----------------------------
st.info("⏳ Data refreshes every 60s automatically.")
time.sleep(60)
st.rerun()

