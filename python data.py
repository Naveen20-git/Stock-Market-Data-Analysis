#import pandas as pd
#import numpy as np
#import matplotlib.pyplot as plt
#import seaborn as sns
#import yfinance as yf
#import plotly.express as px

#print("Pandas:", pd.__version__)
#print("NumPy:", np.__version__)

#print("All libraries imported successfully!")

#import pandas as pd
#import numpy as np
#import yfinance as yf
#import os
#from datetime import datetime

#print("Libraries imported successfully!")

#companies = {
 #   "Reliance": "RELIANCE.NS",
  #  "TCS": "TCS.NS",
   # "Infosys": "INFY.NS",
    #"HDFC_BANK": "HDFCBANK.NS",
 #   "ICICI_BANK": "ICICIBANK.NS",
#}
#print(companies)

#import pandas as pd
#import numpy as np
#import yfinance as yf
#import os

# Define companies
#companies = {
 #   "RELIANCE": "RELIANCE.NS",
  #  "TCS": "TCS.NS",
   # "INFOSYS": "INFY.NS",
   # "HDFC_BANK": "HDFCBANK.NS",
    #"ICICI_BANK": "ICICIBANK.NS"
#}

#print("Companies defined successfully!")

#import pandas as pd


#end_date =  pd.Timestamp.today().normalize()
#start_date = end_date - pd.DateOffset(years=5)

#print("Start Date:", start_date.date())
#print("End Date:", end_date.date())


import os
import yfinance as yf
import pandas as pd

end_date = pd.Timestamp.today().normalize()
start_date = end_date - pd.DateOffset(years=5)


raw_folder = os.path.join("Dataset", "Raw_Data")

os.makedirs(raw_folder, exist_ok=True)


# 5. Download stock data

companies = {
    "RELIANCE": "RELIANCE.NS",
    "TCS": "TCS.NS",
    "INFOSYS": "INFY.NS",
    "HDFC_BANK": "HDFCBANK.NS",
    "ICICI_BANK": "ICICIBANK.NS",
}

all_stocks = []

for company, ticker in companies.items():

    print(f"\nDownloading {company}...")

    try:

        df = yf.download(
            ticker,
            start=start_date,
            end=end_date + pd.Timedelta(days=1),
            auto_adjust=True,
            progress=False
        )

        if df.empty:
            print(f"No data available for {company}")
            continue

         #Handle MultiIndex columns
        if isinstance(df.columns, pd.MultiIndex):
           df.columns = df.columns.get_level_values(0)
        # Reset index
        df = df.reset_index()

         #Add company information
        df["Company"] = company
        df["Ticker"] = ticker

         #Save individual CSV file
        file_path = os.path.join(
            raw_folder,
            f"{company}.csv"
        )

        df.to_csv(file_path, index=False)

        all_stocks.append(df)

        print(f"{company} downloaded successfully!")
        print("Records:", len(df))

    except Exception as e:

        print(f"Error downloading {company}: {e}")


 #6. Combine all company datasets

if all_stocks:

    combined_df = pd.concat(
        all_stocks,
        ignore_index=True
    )

    combined_path = os.path.join(
        raw_folder,
        "all_stocks_raw.csv"
    )

    combined_df.to_csv(
        combined_path,
       index=False
    )

    print("\n================================")
    print("DATA COLLECTION COMPLETED")
    print("================================")

    print("Total Records:", len(combined_df))

    print("\nCompany-wise Records:")
    print(combined_df["Company"].value_counts())

    print("\nDataset Preview:")
    print(combined_df.head())

else:

    print("No stock data downloaded.")

print(combined_df.head())

print("Dataset Shape:", combined_df.shape)

print("\nColumn Names:")
print(combined_df.columns.tolist())

print("\nCompany-wise Records:")
print(combined_df["Company"].value_counts())