
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

# --------------------------------
# 1. Load Dataset
# --------------------------------

df = pd.read_csv("Unemployment in India.csv")

print("Dataset Loaded Successfully!")
print("\nFirst 5 Rows:")
print(df.head())

# --------------------------------
# 2. Data Cleaning
# --------------------------------

# Remove extra spaces from column names
df.columns = df.columns.str.strip()

# Remove extra spaces from text columns
df["Region"] = df["Region"].str.strip()
df["Area"] = df["Area"].str.strip()

# Convert Date into datetime format
df["Date"] = pd.to_datetime(
    df["Date"].astype(str).str.strip(),
    dayfirst=True,
    errors="coerce"
)

# Remove rows with missing important values
df.dropna(
    subset=["Region", "Date",
            "Estimated Unemployment Rate (%)"],
    inplace=True
)

# Remove duplicate rows
df.drop_duplicates(inplace=True)

print("\nDataset Cleaned Successfully!")
print("\nMissing Values:")
print(df.isnull().sum())

print("\nDataset Information:")
print(df.info())

# --------------------------------
# 3. Exploratory Data Analysis
# --------------------------------

print("\nStatistical Summary:")
print(df.describe())

print("\nAverage Unemployment Rate:")
print(df["Estimated Unemployment Rate (%)"].mean())

# --------------------------------
# 4. Monthly Unemployment Analysis
# --------------------------------

monthly_data = df.groupby("Date")[
    "Estimated Unemployment Rate (%)"
].mean().reset_index()

monthly_data = monthly_data.sort_values("Date")

# --------------------------------
# 5. COVID-19 Impact Analysis
# --------------------------------

df["Period"] = np.where(
    df["Date"] < "2020-03-01",
    "Before COVID-19",
    "During COVID-19"
)

covid_analysis = df.groupby("Period")[
    "Estimated Unemployment Rate (%)"
].mean()

print("\nCOVID-19 Impact Analysis:")
print(covid_analysis)

# --------------------------------
# 6. Regional Analysis
# --------------------------------

region_analysis = df.groupby("Region")[
    "Estimated Unemployment Rate (%)"
].mean().sort_values(ascending=False)

print("\nTop 10 Regions with Highest Average Unemployment:")
print(region_analysis.head(10))

# --------------------------------
# 7. Rural vs Urban Analysis
# --------------------------------

area_analysis = df.groupby("Area")[
    "Estimated Unemployment Rate (%)"
].mean()

print("\nRural vs Urban Unemployment:")
print(area_analysis)

# --------------------------------
# 8. Create Output Folder
# --------------------------------

os.makedirs("outputs", exist_ok=True)

# --------------------------------
# 9. Visualization 1
# Monthly Unemployment Trend
# --------------------------------

plt.figure(figsize=(12, 6))

sns.lineplot(
    data=monthly_data,
    x="Date",
    y="Estimated Unemployment Rate (%)",
    marker="o"
)

plt.title("Monthly Unemployment Rate in India")
plt.xlabel("Date")
plt.ylabel("Unemployment Rate (%)")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("outputs/monthly_unemployment.png")
plt.show()

# --------------------------------
# 10. Visualization 2
# COVID-19 Impact
# --------------------------------

plt.figure(figsize=(8, 5))

sns.barplot(
    x=covid_analysis.index,
    y=covid_analysis.values
)

plt.title("Impact of COVID-19 on Unemployment")
plt.xlabel("Period")
plt.ylabel("Average Unemployment Rate (%)")
plt.tight_layout()

plt.savefig("outputs/covid_impact.png")
plt.show()

# --------------------------------
# 11. Visualization 3
# Top 10 Regions
# --------------------------------

plt.figure(figsize=(12, 6))

sns.barplot(
    x=region_analysis.head(10).values,
    y=region_analysis.head(10).index
)

plt.title("Top 10 Regions with Highest Unemployment")
plt.xlabel("Average Unemployment Rate (%)")
plt.ylabel("Region")
plt.tight_layout()

plt.savefig("outputs/top_10_regions.png")
plt.show()

# --------------------------------
# 12. Visualization 4
# Rural vs Urban
# --------------------------------

plt.figure(figsize=(8, 5))

sns.barplot(
    x=area_analysis.index,
    y=area_analysis.values
)

plt.title("Rural vs Urban Unemployment Rate")
plt.xlabel("Area")
plt.ylabel("Average Unemployment Rate (%)")
plt.tight_layout()

plt.savefig("outputs/rural_urban.png")
plt.show()

# --------------------------------
# 13. Final Results
# --------------------------------

print("\n========== PROJECT SUMMARY ==========")

print("Total Records:", len(df))

print(
    "Overall Average Unemployment Rate:",
    round(df["Estimated Unemployment Rate (%)"].mean(), 2),
    "%"
)

print(
    "Highest Unemployment Region:",
    region_analysis.idxmax()
)

print(
    "Highest Monthly Unemployment Rate:",
    round(monthly_data[
        "Estimated Unemployment Rate (%)"
    ].max(), 2),
    "%"
)

print("\nAll Graphs Saved in outputs Folder!")

print("\nCodeAlpha Task 2 Completed Successfully!")
