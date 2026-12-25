#import pandas as pd
#import numpy as np
#import os

#print("Libraries imported successfully!")

# Project folder

import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Input and output paths
raw_file = os.path.join(
    BASE_DIR,
    "Dataset",
    "Raw_Data",
    "all_stocks_raw.csv"
)

clean_folder = os.path.join(
    BASE_DIR,
    "Dataset",
    "Cleaned_Data"
)

os.makedirs(clean_folder, exist_ok=True)

# Load raw data
import pandas as pd
df = pd.read_csv(raw_file)

print("Raw dataset loaded successfully!")
print("Dataset shape:", df.shape)

print(df.head())

# Remove unnecessary spaces from column names
df.columns = df.columns.str.strip()

# Standardize date column name
if "Datetime" in df.columns and "Date" not in df.columns:
    df.rename(columns={"Datetime": "Date"}, inplace=True)

print("Column names:")
print(df.columns.tolist())

print("\nMissing values before cleaning:")

print(df.isnull().sum())

print("Duplicates before cleaning:", df.duplicated().sum())

df.drop_duplicates(
    subset=["Date", "Ticker"],
    keep="first",
    inplace=True
)

print("Duplicates after cleaning:", df.duplicated().sum())

# Convert Date column
df["Date"] = pd.to_datetime(
    df["Date"],
    errors="coerce"
)

# Convert numerical columns
numeric_columns = [
    "Open",
    "High",
    "Low",
    "Close",
    "Volume"
]

for column in numeric_columns:
    df[column] = pd.to_numeric(
        df[column],
        errors="coerce"
    )

print("\nUpdated data types:")
print(df.dtypes)

# Remove records without essential information
df.dropna(
    subset=[
        "Date",
        "Company",
        "Ticker",
        "Open",
        "High",
        "Low",
        "Close"
    ],
    inplace=True
)

# Remove invalid or non-positive prices
price_columns = ["Open", "High", "Low", "Close"]

df = df[
    (df[price_columns] > 0).all(axis=1)
]

# Sort records
df.sort_values(
    by=["Company", "Date"],
    inplace=True
)

df.reset_index(drop=True, inplace=True)

print("Missing essential records removed!")

# Daily percentage return
df["Daily_Return"] = (
    df.groupby("Ticker")["Close"]
      .pct_change(fill_method=None) * 100
)

# 20-day moving average
df["MA_20"] = (
    df.groupby("Ticker")["Close"]
      .transform(lambda x: x.rolling(20).mean())
)

# 50-day moving average
df["MA_50"] = (
    df.groupby("Ticker")["Close"]
      .transform(lambda x: x.rolling(50).mean())
)

print("Analytical columns created successfully!")

clean_file = os.path.join(
    clean_folder,
    "stock_market_cleaned.csv"
)

df.to_csv(clean_file, index=False)

print("\nCleaned dataset saved successfully!")
print("File location:", clean_file)

print("\n========== FINAL DATA QUALITY REPORT ==========")

print("Total records:", len(df))

print("\nCompany-wise records:")
print(df["Company"].value_counts())

print("\nMissing values:")
print(df.isnull().sum())

print("\nDuplicate records:", df.duplicated(
    subset=["Date", "Ticker"]
).sum())

print("\nFinal dataset shape:", df.shape)

print("\nFirst five records:")
print(df.head())

print("\nDATA CLEANING COMPLETED!")