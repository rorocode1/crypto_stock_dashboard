# 📊 Real-Time Crypto & Stock Dashboard

![Python](https://img.shields.io/badge/Python-3.9%2B-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-1.25.0-orange)
![Status](https://img.shields.io/badge/Status-Active-brightgreen)

**Track live cryptocurrency and stock prices with interactive, real-time charts — perfect for financial insights and data visualization.**

---

## 🚀 Features

- **💰 Cryptocurrency Prices:** Live data from [CoinGecko API](https://www.coingecko.com/en/api)  
- **📈 Stock Prices:** Live data using [yfinance](https://pypi.org/project/yfinance/)  
- **📊 Interactive Charts:** Line charts for crypto trends and bar charts for stocks  
- **⏱ Auto Refresh:** Updates every 60 seconds  
- **⚠️ Error Handling:** Graceful messages if API or data issues occur  
- **🖥 Session History:** Keeps historical data in charts for trends  

---

## 💻 Tech Stack

- Python 3.x  
- [Streamlit](https://streamlit.io/) for interactive web UI  
- [Pandas](https://pandas.pydata.org/) for data manipulation  
- [Requests](https://pypi.org/project/requests/) for API calls  
- [yfinance](https://pypi.org/project/yfinance/) for stock data  


---

## 🔧 How to Run Locally

1. Clone the repository:  
```bash
git clone https://github.com/rorocode1/crypto_stock_dashboard.git
          
Navigate to the project folder:

cd crypto_stock_dashboard

Create a virtual environment:

python -m venv .venv
.venv\Scripts\activate       # Windows
source .venv/bin/activate    # Mac/Linux

Install dependencies:

pip install -r requirements.txt


Launch the dashboard:

streamlit run app.py


🔑 Usage

Enter comma-separated cryptocurrency IDs (e.g., bitcoin,ethereum,cardano)

Enter comma-separated stock tickers (e.g., AAPL,GOOGL,TSLA)

Watch live tables and charts update automatically every 60s