
# =====================================================
# STOCK MARKET DATA ANALYSIS
# STEP 5: ADVANCED STOCK PERFORMANCE ANALYSIS
# =====================================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

print("Libraries imported successfully!")

# -----------------------------------------------------
# 1. LOAD DATASET
# -----------------------------------------------------

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

input_file = os.path.join(
    BASE_DIR,
    "Dataset",
    "Cleaned_Data",
    "stock_market_cleaned.csv"
)

visual_folder = os.path.join(
    BASE_DIR,
    "Visualizations"
)

os.makedirs(visual_folder, exist_ok=True)

df = pd.read_csv(input_file)

df["Date"] = pd.to_datetime(df["Date"])

df = df.sort_values(["Company", "Date"]).copy()

print("\nDataset loaded successfully!")
print("Dataset shape:", df.shape)


# -----------------------------------------------------
# 2. CALCULATE DAILY RETURNS
# -----------------------------------------------------

df["Daily_Return"] = (
    df.groupby("Ticker")["Close"]
      .pct_change(fill_method=None) * 100
)

print("\nDaily returns calculated!")


# -----------------------------------------------------
# 3. CUMULATIVE RETURNS
# -----------------------------------------------------

df["Cumulative_Return"] = (
    df.groupby("Ticker")["Close"]
      .transform(lambda x: (x / x.iloc[0] - 1) * 100)
)

print("Cumulative returns calculated!")


# -----------------------------------------------------
# 4. NORMALIZED STOCK PERFORMANCE
# -----------------------------------------------------

df["Normalized_Price"] = (
    df.groupby("Ticker")["Close"]
      .transform(lambda x: x / x.iloc[0] * 100)
)

plt.figure(figsize=(14, 7))

for company in df["Company"].unique():

    company_data = df[df["Company"] == company]

    plt.plot(
        company_data["Date"],
        company_data["Normalized_Price"],
        label=company
    )

plt.title("Five-Year Stock Performance (Base = 100)")
plt.xlabel("Date")
plt.ylabel("Normalized Price Index")
plt.legend()
plt.grid(True)
plt.tight_layout()

plt.savefig(
    os.path.join(visual_folder, "normalized_stock_performance.png"),
    dpi=300
)

plt.close()


# -----------------------------------------------------
# 5. CUMULATIVE RETURN COMPARISON
# -----------------------------------------------------

plt.figure(figsize=(14, 7))

for company in df["Company"].unique():

    company_data = df[df["Company"] == company]

    plt.plot(
        company_data["Date"],
        company_data["Cumulative_Return"],
        label=company
    )

plt.title("Cumulative Stock Returns")
plt.xlabel("Date")
plt.ylabel("Cumulative Return (%)")
plt.legend()
plt.grid(True)
plt.tight_layout()

plt.savefig(
    os.path.join(visual_folder, "cumulative_returns.png"),
    dpi=300
)

plt.close()


# -----------------------------------------------------
# 6. MONTHLY RETURNS
# -----------------------------------------------------

df["Month"] = df["Date"].dt.to_period("M")

monthly_prices = (
    df.groupby(["Company", "Month"])["Close"]
      .last()
      .reset_index()
)

monthly_prices["Monthly_Return"] = (
    monthly_prices.groupby("Company")["Close"]
    .pct_change(fill_method=None) * 100
)

monthly_prices.to_csv(
    os.path.join(visual_folder, "monthly_returns.csv"),
    index=False
)

monthly_pivot = monthly_prices.pivot(
    index="Company",
    columns="Month",
    values="Monthly_Return"
)

plt.figure(figsize=(16, 6))

sns.heatmap(
    monthly_pivot,
    cmap="RdYlGn",
    center=0,
    cbar_kws={"label": "Monthly Return (%)"}
)

plt.title("Monthly Stock Returns Heatmap")
plt.xlabel("Month")
plt.ylabel("Company")
plt.tight_layout()

plt.savefig(
    os.path.join(visual_folder, "monthly_returns_heatmap.png"),
    dpi=300
)

plt.close()


# -----------------------------------------------------
# 7. YEARLY RETURNS
# -----------------------------------------------------

df["Year"] = df["Date"].dt.year

yearly_prices = (
    df.groupby(["Company", "Year"])["Close"]
      .last()
      .reset_index()
)

yearly_prices["Yearly_Return"] = (
    yearly_prices.groupby("Company")["Close"]
    .pct_change(fill_method=None) * 100
)

yearly_prices.to_csv(
    os.path.join(visual_folder, "yearly_returns.csv"),
    index=False
)

yearly_pivot = yearly_prices.pivot(
    index="Year",
    columns="Company",
    values="Yearly_Return"
)

yearly_pivot.plot(
    kind="bar",
    figsize=(13, 7)
)

plt.title("Yearly Stock Returns Comparison")
plt.xlabel("Year")
plt.ylabel("Yearly Return (%)")
plt.xticks(rotation=0)
plt.grid(axis="y")
plt.tight_layout()

plt.savefig(
    os.path.join(visual_folder, "yearly_returns.png"),
    dpi=300
)

plt.close()


# -----------------------------------------------------
# 8. ROLLING 30-DAY VOLATILITY
# -----------------------------------------------------

df["Rolling_Volatility_30D"] = (
    df.groupby("Ticker")["Daily_Return"]
      .transform(
          lambda x: x.rolling(30).std() * np.sqrt(252)
      )
)

plt.figure(figsize=(14, 7))

for company in df["Company"].unique():

    company_data = df[df["Company"] == company]

    plt.plot(
        company_data["Date"],
        company_data["Rolling_Volatility_30D"] * 100,
        label=company
    )

plt.title("30-Day Rolling Annualized Volatility")
plt.xlabel("Date")
plt.ylabel("Annualized Volatility (%)")
plt.legend()
plt.grid(True)
plt.tight_layout()

plt.savefig(
    os.path.join(visual_folder, "rolling_volatility.png"),
    dpi=300
)

plt.close()


# -----------------------------------------------------
# 9. DRAWDOWN ANALYSIS
# -----------------------------------------------------

df["Running_Peak"] = (
    df.groupby("Ticker")["Close"].cummax()
)

df["Drawdown"] = (
    (df["Close"] / df["Running_Peak"] - 1) * 100
)

plt.figure(figsize=(14, 7))

for company in df["Company"].unique():

    company_data = df[df["Company"] == company]

    plt.plot(
        company_data["Date"],
        company_data["Drawdown"],
        label=company
    )

plt.title("Stock Market Drawdown Analysis")
plt.xlabel("Date")
plt.ylabel("Drawdown (%)")
plt.legend()
plt.grid(True)
plt.tight_layout()

plt.savefig(
    os.path.join(visual_folder, "drawdown_analysis.png"),
    dpi=300
)

plt.close()


# -----------------------------------------------------
# 10. PERFORMANCE SUMMARY
# -----------------------------------------------------

performance = []

for company, group in df.groupby("Company"):

    group = group.sort_values("Date")

    first_price = group["Close"].iloc[0]
    last_price = group["Close"].iloc[-1]

    total_return = (
        (last_price / first_price) - 1
    ) * 100

    days = (
        group["Date"].iloc[-1] -
        group["Date"].iloc[0]
    ).days

    years = days / 365.25

    if years > 0:
        cagr = (
            (last_price / first_price) ** (1 / years) - 1
        ) * 100
    else:
        cagr = np.nan

    annualized_volatility = (
        group["Daily_Return"].std() * np.sqrt(252)
    ) * 100

    maximum_drawdown = group["Drawdown"].min()

    performance.append({
        "Company": company,
        "First_Price": first_price,
        "Last_Price": last_price,
        "Total_Return_Percent": total_return,
        "CAGR_Percent": cagr,
        "Annualized_Volatility_Percent": annualized_volatility,
        "Maximum_Drawdown_Percent": maximum_drawdown
    })

performance_df = pd.DataFrame(performance)

performance_df = performance_df.sort_values(
    "Total_Return_Percent",
    ascending=False
)

performance_df.to_csv(
    os.path.join(visual_folder, "performance_summary.csv"),
    index=False
)

print("\n========== PERFORMANCE SUMMARY ==========")
print(performance_df.round(2).to_string(index=False))


# -----------------------------------------------------
# 11. TOTAL RETURN COMPARISON CHART
# -----------------------------------------------------

plt.figure(figsize=(11, 6))

sns.barplot(
    data=performance_df,
    x="Company",
    y="Total_Return_Percent"
)

plt.title("Five-Year Total Return Comparison")
plt.xlabel("Company")
plt.ylabel("Total Return (%)")
plt.xticks(rotation=25)
plt.grid(axis="y")
plt.tight_layout()

plt.savefig(
    os.path.join(visual_folder, "total_return_comparison.png"),
    dpi=300
)

plt.close()


# -----------------------------------------------------
# 12. SAVE COMPLETE ANALYSIS DATASET
# -----------------------------------------------------

advanced_file = os.path.join(
    BASE_DIR,
    "Dataset",
    "Cleaned_Data",
    "stock_market_advanced.csv"
)

df.to_csv(advanced_file, index=False)


# -----------------------------------------------------
# 13. FINAL MESSAGE
# -----------------------------------------------------

print("\n==========================================")
print("ADVANCED STOCK ANALYSIS COMPLETED!")
print("==========================================")

print("\nBest total return in this dataset:")
print(performance_df.iloc[0]["Company"])

print("\nBest CAGR in this dataset:")
print(
    performance_df.loc[
        performance_df["CAGR_Percent"].idxmax(),
        "Company"
    ]
)

print("\nAll advanced analysis files saved!")

company_data["Rolling_Volatility_30D"] * 100
company_data["Rolling_Volatility_30D"]
annualized_volatility = (
    group["Daily_Return"].std() * np.sqrt(252)
)