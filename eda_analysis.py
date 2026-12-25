# ==========================================
# STOCK MARKET DATA ANALYSIS
# STEP 4: EXPLORATORY DATA ANALYSIS
# ==========================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

print("Libraries imported successfully!")

# Project directory
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Dataset path
file_path = os.path.join(
    BASE_DIR,
    "Dataset",
    "Cleaned_Data",
    "stock_market_cleaned.csv"
)

# Visualization folder
visual_folder = os.path.join(
    BASE_DIR,
    "Visualizations"
)

os.makedirs(visual_folder, exist_ok=True)

# Load dataset
df = pd.read_csv(file_path)

df["Date"] = pd.to_datetime(df["Date"])

print("\nDataset loaded successfully!")

print("Dataset shape:", df.shape)

print("\nFirst five records:")
print(df.head())

print("\nCompanies:")
print(df["Company"].unique())

# ==========================================
# ANALYSIS 1: DESCRIPTIVE STATISTICS
# ==========================================

print("\n========== DESCRIPTIVE STATISTICS ==========")

statistics = df.groupby("Company")["Close"].agg(
    ["mean", "median", "min", "max", "std"]
)

print(statistics)

statistics.to_csv(
    os.path.join(
        visual_folder,
        "descriptive_statistics.csv"
    )
)

print("\nDescriptive statistics saved!")

# ==========================================
# ANALYSIS 2: STOCK PRICE TRENDS
# ==========================================

#plt.figure(figsize=(14, 7))

#for company in df["Company"].unique():

 #   company_data = df[df["Company"] == company]

#    plt.plot(
    #    company_data["Date"],
   #     company_data["Close"],
  #      label=company
 #   )

#plt.title("Five-Year Stock Price Trends")
#plt.xlabel("Date")
#plt.ylabel("Adjusted Closing Price (INR)")
#plt.legend()
#plt.grid(True)
#plt.tight_layout()

#plt.savefig(
    #os.path.join(
    #    visual_folder,
   #     "stock_price_trends.png"
  #  ),
 #   dpi=300
#)

#plt.show()

# ==========================================
# ANALYSIS 3: DAILY RETURNS
# ==========================================

#plt.figure(figsize=(14, 7))

#for company in df["Company"].unique():

    #company_data = df[df["Company"] == company]

    #plt.plot(
     #   company_data["Date"],
    #    company_data["Daily_Return"],
   #     label=company,
  #      alpha=0.7
 #   )

#plt.title("Daily Stock Returns Comparison")
#plt.xlabel("Date")
#plt.ylabel("Daily Return (%)")
#plt.legend()
#plt.grid(True)
#plt.tight_layout()

#plt.savefig(
    #os.path.join(
    #    visual_folder,
   #     "daily_returns.png"
  #  ),
 #   dpi=300
#)

#plt.show()

# ==========================================
# ANALYSIS 4: RETURN DISTRIBUTION
# ==========================================

#plt.figure(figsize=(12, 7))

#for company in df["Company"].unique():

    #company_data = df[df["Company"] == company]

    #sns.histplot(
        #company_data["Daily_Return"].dropna(),
       # bins=50,
      #  kde=True,
     #   label=company,
    #    stat="density",
   #     element="step",
  #      fill=False
 #   )

#plt.title("Distribution of Daily Stock Returns")
#plt.xlabel("Daily Return (%)")
#plt.ylabel("Density")
#plt.legend()
#plt.tight_layout()

#plt.savefig(
    #os.path.join(
    #    visual_folder,
   #     "return_distribution.png"
  #  ),
 #   dpi=300
#)

#plt.show()

# ==========================================
# ANALYSIS 5: TRADING VOLUME
# ==========================================

#volume_data = (
   # df.groupby("Company")["Volume"]
  #  .mean()
 #   .sort_values(ascending=False)
#)

#plt.figure(figsize=(10, 6))

#volume_data.plot(
  #  kind="bar",
 #   title="Average Daily Trading Volume"
#)

#plt.xlabel("Company")
#plt.ylabel("Average Trading Volume")
#plt.xticks(rotation=30)
#plt.tight_layout()

#plt.savefig(
    #os.path.join(
    #    visual_folder,
   #     "average_trading_volume.png"
  #  ),
 #   dpi=300
#)

#plt.show()

#print("\nAverage trading volume:")
#print(volume_data)

# ==========================================
# ANALYSIS 6: CORRELATION ANALYSIS
# ==========================================

#return_data = df.pivot(
   # index="Date",
  #  columns="Company",
 #   values="Daily_Return"
#)

#correlation = return_data.corr()

#print("\nCorrelation Matrix:")
#print(correlation)

#plt.figure(figsize=(10, 7))

#sns.heatmap(
    #correlation,
    #annot=True,
   # cmap="coolwarm",
  #  fmt=".2f",
 #   linewidths=0.5
#)

#plt.title("Stock Daily Return Correlation")

#plt.tight_layout()

#plt.savefig(
    #os.path.join(
    #    visual_folder,
   #     "correlation_heatmap.png"
  #  ),
 #   dpi=300
#)

#plt.show()

#correlation.to_csv(
    #os.path.join(
   #     visual_folder,
  #      "correlation_matrix.csv"
 #   )
#)

# ==========================================
# ANALYSIS 7: ANNUALIZED VOLATILITY
# ==========================================

volatility = (
    df.groupby("Company")["Daily_Return"]
    .std() * np.sqrt(252)
)

volatility = volatility.sort_values(
    ascending=False
)

print("\nAnnualized Volatility:")
print((volatility * 100).round(2).astype(str) + "%")

plt.figure(figsize=(10, 6))

(volatility * 100).plot(
    kind="bar",
    title="Annualized Stock Return Volatility"
)

plt.xlabel("Company")
plt.ylabel("Annualized Volatility (%)")
plt.xticks(rotation=30)
plt.tight_layout()

plt.savefig(
    os.path.join(
        visual_folder,
        "annualized_volatility.png"
    ),
    dpi=300
)

plt.show()

# ==========================================
# FINAL EDA SUMMARY
# ==========================================

summary = df.groupby("Company").agg(
    Average_Price=("Close", "mean"),
    Highest_Price=("Close", "max"),
    Lowest_Price=("Close", "min"),
    Average_Volume=("Volume", "mean"),
    Average_Daily_Return=("Daily_Return", "mean")
)

summary["Annualized_Volatility"] = (
    df.groupby("Company")["Daily_Return"].std()
    * np.sqrt(252)
)

summary.to_csv(
    os.path.join(
        visual_folder,
        "eda_summary.csv"
    )
)

print("\n================================")
print("EXPLORATORY DATA ANALYSIS COMPLETED")
print("================================")

print(summary.round(4))