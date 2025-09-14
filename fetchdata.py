import requests
import pandas as pd
import time
import os

# Create a folder to store Excel files
folder_name = "MAANG_Excel"
if not os.path.exists(folder_name):
    os.makedirs(folder_name)

# Your Alpha Vantage API key
API_KEY = "REWCKG56PWXPCZXA"

def fetch_stock_data(symbol):
    """
    Fetch daily stock data from Alpha Vantage for a given symbol.
    Returns a pandas DataFrame.
    """
    url = f"https://www.alphavantage.co/query?function=TIME_SERIES_DAILY&symbol={symbol}&outputsize=full&apikey={API_KEY}"
    response = requests.get(url)
    data = response.json()

    if "Time Series (Daily)" not in data:
        print(f"Error fetching {symbol}:", data)
        return None

    df = pd.DataFrame(data["Time Series (Daily)"]).T
    df.index = pd.to_datetime(df.index)
    df = df.sort_index()
    df = df.astype(float)

    df.rename(columns={
        "1. open": "Open",
        "2. high": "High",
        "3. low": "Low",
        "4. close": "Close",
        "5. volume": "Volume"
    }, inplace=True)

    df = df.reset_index()
    df.rename(columns={"index": "Date"}, inplace=True)

    return df

# List of MAANG stocks
maang_stocks = ["META", "AAPL", "AMZN", "NFLX", "GOOGL"]

# Dictionary to store all data
all_data = {}

# Save all stocks into one Excel file with separate sheets
output_file = os.path.join(folder_name, "MAANG_stock_data.xlsx")
with pd.ExcelWriter(output_file, engine='xlsxwriter') as writer:
    for symbol in maang_stocks:
        df = fetch_stock_data(symbol)
        if df is not None:
            df.to_excel(writer, sheet_name=symbol, index=False)
            print(f"{symbol} saved to sheet in {output_file}")
            all_data[symbol] = df
        time.sleep(12)  # avoid API rate limit
