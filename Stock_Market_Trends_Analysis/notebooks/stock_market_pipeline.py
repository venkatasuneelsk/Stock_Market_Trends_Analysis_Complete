import os
import subprocess
import numpy as np
import pandas as pd
import yfinance as yf
from sqlalchemy import create_engine, text

STOCKS = {
    "RELIANCE.NS": "Reliance Industries",
    "TCS.NS": "Tata Consultancy Services",
    "INFY.NS": "Infosys",
    "HDFCBANK.NS": "HDFC Bank",
    "ICICIBANK.NS": "ICICI Bank",
}

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW_DIR = os.path.join(BASE_DIR, "dataset", "raw")
PROCESSED_DIR = os.path.join(BASE_DIR, "dataset", "processed")
POWERBI_DIR = os.path.join(BASE_DIR, "dashboard", "powerbi_data")
os.makedirs(RAW_DIR, exist_ok=True)
os.makedirs(PROCESSED_DIR, exist_ok=True)
os.makedirs(POWERBI_DIR, exist_ok=True)

frames = []
for ticker, company in STOCKS.items():
    df_t = yf.download(ticker, period="5y", interval="1d", auto_adjust=True, progress=False, threads=False)
    if isinstance(df_t.columns, pd.MultiIndex):
        df_t = df_t.xs(ticker, axis=1, level=-1)
    df_t = df_t.reset_index()
    df_t["Ticker"] = ticker
    df_t["Company"] = company
    df_t = df_t[["Date", "Ticker", "Company", "Open", "High", "Low", "Close", "Volume"]]
    raw_path = os.path.join(RAW_DIR, f"{ticker.replace('.', '_')}_raw.csv")
    df_t.to_csv(raw_path, index=False)
    frames.append(df_t)

raw_all = pd.concat(frames, ignore_index=True)
raw_all["Date"] = pd.to_datetime(raw_all["Date"], errors="coerce")
clean = raw_all.dropna(subset=["Date", "Open", "High", "Low", "Close"]).sort_values(["Ticker", "Date"]).reset_index(drop=True)
clean.to_csv(os.path.join(PROCESSED_DIR, "stock_market_cleaned.csv"), index=False)

df = clean.copy()
df["Daily_Return"] = df.groupby("Ticker")["Close"].pct_change() * 100
df["Cumulative_Return"] = df.groupby("Ticker")["Close"].transform(lambda x: (x / x.iloc[0] - 1) * 100)
df["MA_20"] = df.groupby("Ticker")["Close"].transform(lambda x: x.rolling(20).mean())
df["MA_50"] = df.groupby("Ticker")["Close"].transform(lambda x: x.rolling(50).mean())
df["MA_200"] = df.groupby("Ticker")["Close"].transform(lambda x: x.rolling(200).mean())
df["Volatility_20"] = df.groupby("Ticker")["Daily_Return"].transform(lambda x: x.rolling(20).std() * np.sqrt(252))
df["Running_Peak"] = df.groupby("Ticker")["Close"].cummax()
df["Drawdown"] = (df["Close"] / df["Running_Peak"] - 1) * 100
df.to_csv(os.path.join(PROCESSED_DIR, "stock_market_features.csv"), index=False)
df.to_csv(os.path.join(POWERBI_DIR, "Stock_Prices.csv"), index=False)
print("Pipeline completed successfully.")
