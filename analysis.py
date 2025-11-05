# 📊 COVID-19 Data Cleaning & Analysis Project
# --------------------------------------------
# This project performs end-to-end data analysis on COVID-19 deaths across regions.
# It includes data cleaning, transformation, analysis, and visualization using Pandas & Matplotlib.

import pandas as pd
import matplotlib.pyplot as plt

# 📥 Read dataset
df = pd.read_csv("cumulative-covid-deaths-region.csv")

# 🌍 Mapping region names to codes (for missing entries)
region_codes = {
    'Africa': 'AFR',
    'Asia': 'ASI',
    'Asia excl. China': 'ASI_X_CN',
    'Europe': 'EUR',
    'European Union (27)': 'EU27',
    'High-income countries': 'HIGH_INC',
    'Low-income countries': 'LOW_INC',
    'Lower-middle-income countries': 'LOW_MID_INC',
    'North America': 'NA',
    'Oceania': 'OCE',
    'South America': 'SA',
    'Upper-middle-income countries': 'UP_MID_INC',
    'World excl. China': 'WORLD_X_CN',
    'World excl. China and South Korea': 'WORLD_X_CN_KR',
    'World excl. China, South Korea, Japan and Singapore': 'WORLD_X_CN_KR_JP_SG'
}

# 🧹 Fill missing 'Code' values using corresponding 'Entity' mapping
df['Code'] = df['Code'].fillna(df['Entity'].map(region_codes))

# 🕓 Convert 'Day' column to datetime format
df['Day'] = pd.to_datetime(df['Day'])

# 📅 Display the overall time range of the dataset
first_date = df['Day'].min()
last_date = df['Day'].max()
print(f"\n📆 Dataset covers the period from {first_date.date()} to {last_date.date()}")

# 🇮🇳 Filter data for India
india = df[df['Entity'] == 'India']

# 🔍 Find India's first and last recorded dates
india_first_date = india['Day'].min()
india_last_date = india['Day'].max()
print(f"🇮🇳 India's recorded data starts on {india_first_date.date()} and ends on {india_last_date.date()}")

# ℹ️ Display summary info for India's data
print("\n📋 Information about India's dataset:")
print(india.info())

# ------------------------------------------------------------
# 🧠 ANALYSIS SECTION
# ------------------------------------------------------------

# 🪜 Sort dataset by date (earliest to latest)
sorted_dataset_by_date = df.sort_values(by="Day", ascending=True)

# 🌎 Find the country with the highest total confirmed deaths
country_with_highest_total_deaths = df.loc[df['Total confirmed deaths due to COVID-19'].idxmax()]['Entity']
print(f"\n💀 Country with the highest total confirmed deaths: {country_with_highest_total_deaths}")

# ------------------------------------------------------------
# 📈 VISUALIZATION 1: Cumulative & Daily Deaths (India)
# ------------------------------------------------------------

# Extract relevant columns
day_india = india['Day']
deaths_india = india['Total confirmed deaths due to COVID-19']

# Plot cumulative deaths (total) and daily deaths (difference)
plt.plot(day_india, deaths_india, label="Cumulative deaths (India)")
plt.plot(day_india, deaths_india.diff(), label="Daily deaths (India)")
plt.title("Cumulative vs Daily COVID-19 Deaths in India")
plt.xlabel("Date")
plt.ylabel("Number of deaths")
plt.legend()

# ------------------------------------------------------------
# 📊 TOP 5 COUNTRIES BY TOTAL DEATHS
# ------------------------------------------------------------
top_5_countries = (
    df.groupby('Entity')['Total confirmed deaths due to COVID-19']
    .max()
    .sort_values(ascending=False)
    .head(5)
)
print("\n🌍 Top 5 countries with highest total deaths:")
print(top_5_countries)

# ------------------------------------------------------------
# 💀 India's Deadliest Day
# ------------------------------------------------------------
india['Daily Deaths'] = india['Total confirmed deaths due to COVID-19'].diff()
india_most_deaths_day = india.loc[india['Daily Deaths'].idxmax()]
print(f"\n🔥 India's deadliest day was on {india_most_deaths_day['Day'].date()} with {int(india_most_deaths_day['Daily Deaths'])} deaths recorded.")

# ------------------------------------------------------------
# 📉 VISUALIZATION 2: Smoothed Daily Deaths (India)
# ------------------------------------------------------------

# Calculate daily new deaths and apply a 7-day moving average to smooth the curve
daily_deaths = deaths_india.diff()
smooth_deaths = daily_deaths.rolling(window=7).mean()

plt.figure(figsize=(10, 5))
plt.plot(day_india, daily_deaths, color='lightgray', label='Daily deaths (raw)')
plt.plot(day_india, smooth_deaths, color='red', label='7-day moving average')
plt.title("Daily COVID-19 Deaths in India (Smoothed)")
plt.xlabel("Date")
plt.ylabel("Number of deaths")
plt.legend()

# ------------------------------------------------------------
# 🇮🇳 vs 🇺🇸 VISUALIZATION 3: Country Comparison (Cumulative Deaths)
# ------------------------------------------------------------
plt.figure(figsize=(10, 5))
plt.plot(india['Day'], india['Total confirmed deaths due to COVID-19'], color='red', label='India')
plt.plot(df[df['Entity'] == 'United States']['Day'],
         df[df['Entity'] == 'United States']['Total confirmed deaths due to COVID-19'],
         color='blue', label='United States')

plt.title("COVID-19 Cumulative Deaths: India vs United States")
plt.xlabel("Date")
plt.ylabel("Number of deaths")
plt.legend()

# ------------------------------------------------------------
# 📊 DISPLAY ALL PLOTS
# ------------------------------------------------------------
plt.show()

print("\n✅ Analysis complete! Visualizations successfully generated.\n")


#write to a new csv file
df.to_csv("cumulative-covid-deaths-region-updated.csv", index=False)


