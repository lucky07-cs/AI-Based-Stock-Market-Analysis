import pandas as pd
import glob
import os

files = glob.glob("Stock_Data/*_stock_data.csv")

for file in files:
    df = pd.read_csv(file, header=0, skiprows=[1])

    df.to_csv(file, index=False)

    print(os.path.basename(file), "Fixed!")

print("All CSV files fixed!")