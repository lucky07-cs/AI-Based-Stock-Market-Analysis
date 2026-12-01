import yfinance as yf
import pandas as pd
import os

os.makedirs("Stock_Data", exist_ok=True)

companies = {
    "RELIANCE": "RELIANCE.NS",
    "TCS": "TCS.NS",
    "INFOSYS": "INFY.NS",
    "HDFC_BANK": "HDFCBANK.NS",
    "SBI": "SBIN.NS"
}

for name, ticker in companies.items():

    print(f"Downloading {name}...")

    data = yf.download(ticker, period="5y", auto_adjust=False)

    if not data.empty:

        # Remove extra ticker header
        if isinstance(data.columns, pd.MultiIndex):
            data.columns = data.columns.get_level_values(0)

        # Add Date as a normal column
        data.index.name = "Date"
        data = data.reset_index()

        # Save clean CSV
        data.to_csv(
            f"Stock_Data/{name}_stock_data.csv",
            index=False
        )

        print(f"{name} CSV saved successfully!")

print("All CSV files updated!")