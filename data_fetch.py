import requests
import pandas as pd

# Function to get crypto prices
def get_crypto_prices():
    url = "https://api.coingecko.com/api/v3/coins/markets"
    params = {"vs_currency": "usd", "ids": "bitcoin,ethereum,cardano"}
    response = requests.get(url, params=params)
    data = response.json()  # JSON → Python dict/list
    df = pd.DataFrame(data)  # Convert to pandas DataFrame
    df = df[['id', 'current_price', 'market_cap', 'total_volume']]  # Keep important columns
    return df
# Function to get stock prices
def get_stock_prices():
    stocks = ["AAPL", "GOOGL", "TSLA"]  # Add more stock symbols if needed
    stock_data = []

    for symbol in stocks:
        url = f"https://query1.finance.yahoo.com/v7/finance/quote?symbols={symbol}"
        response = requests.get(url)
        data = response.json()
        price = data['quoteResponse']['result'][0]['regularMarketPrice']
        stock_data.append({"symbol": symbol, "price": price})

    return pd.DataFrame(stock_data)
