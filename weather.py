# Name:simer dargan
# Project Title: Weather Data Visualizer

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# ---------------------------------------
# TASK 1: LOAD DATA
# ---------------------------------------
df = pd.read_csv("weather.csv")     # <-- replace with your file
print(df.head())
print(df.info())
print(df.describe())

# ---------------------------------------
# TASK 2: CLEANING
# ---------------------------------------
df = df.dropna()                    # remove missing rows

# convert date column to datetime
df['date'] = pd.to_datetime(df['date'])

# keep only needed columns
df = df[['date', 'temperature', 'rainfall', 'humidity']]

# ---------------------------------------
# TASK 3: STATISTICS (NumPy)
# ---------------------------------------
temp = df['temperature']

print("Mean Temp:", np.mean(temp))
print("Min Temp:", np.min(temp))
print("Max Temp:", np.max(temp))
print("Std Dev Temp:", np.std(temp))

# daily → already daily  
# monthly stats
df['month'] = df['date'].dt.month
monthly_stats = df.groupby('month')['temperature'].mean()
print(monthly_stats)

# yearly stats
df['year'] = df['date'].dt.year
yearly_stats = df.groupby('year')['temperature'].mean()
print(yearly_stats)

# ---------------------------------------
# TASK 4: VISUALIZATION
# ---------------------------------------

# Line chart – daily temperature
plt.figure()
plt.plot(df['date'], df['temperature'])
plt.title("Daily Temperature")
plt.xlabel("Date")
plt.ylabel("Temperature")
plt.savefig("daily_temperature.png")
plt.close()

# Bar chart – monthly rainfall
monthly_rain = df.groupby('month')['rainfall'].sum()
plt.figure()
plt.bar(monthly_rain.index, monthly_rain.values)
plt.title("Monthly Rainfall")
plt.xlabel("Month")
plt.ylabel("Rainfall")
plt.savefig("monthly_rainfall.png")
plt.close()

# Scatter – humidity vs temperature
plt.figure()
plt.scatter(df['temperature'], df['humidity'])
plt.title("Humidity vs Temperature")
plt.xlabel("Temperature")
plt.ylabel("Humidity")
plt.savefig("humidity_vs_temperature.png")
plt.close()

# Combined figure
plt.figure()
plt.subplot(2,1,1)
plt.plot(df['date'], df['temperature'])
plt.title("Temperature Trend")

plt.subplot(2,1,2)
plt.scatter(df['temperature'], df['humidity'])
plt.title("Humidity vs Temp")

plt.tight_layout()
plt.savefig("combined_plots.png")
plt.close()

# ---------------------------------------
# TASK 5: GROUPING
# ---------------------------------------
season_stats = df.groupby('month')[['temperature','rainfall','humidity']].mean()
print(season_stats)

# ---------------------------------------
# TASK 6: EXPORT
# ---------------------------------------
df.to_csv("cleaned_weather.csv", index=False)

with open("summary_report.txt", "w") as f:
    f.write("Weather Data Summary Report\n")
    f.write("----------------------------------\n")
    f.write(f"Average Temperature: {np.mean(temp)}\n")
    f.write(f"Max Temperature: {np.max(temp)}\n")
    f.write(f"Min Temperature: {np.min(temp)}\n")
    f.write("Monthly Rainfall:\n")
    f.write(str(monthly_rain))