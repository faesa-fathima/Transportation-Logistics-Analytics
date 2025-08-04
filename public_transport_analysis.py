import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime

plt.ioff()  # Turn off interactive mode for matplotlib (for Flask usage)

# --- Load dataset with proper memory settings ---
df = pd.read_csv("dfTransjakarta.csv", low_memory=False)

# --- Convert datetime fields ---
df['tapInTime'] = pd.to_datetime(df['tapInTime'], format='%d-%m-%Y %H:%M', errors='coerce')
df['tapOutTime'] = pd.to_datetime(df['tapOutTime'], format='%d-%m-%Y %H:%M', errors='coerce')

# --- Filter out rows with missing times ---
df = df.dropna(subset=['tapInTime', 'tapOutTime'])

# --- Compute trip duration ---
df['TripDurationMin'] = (df['tapOutTime'] - df['tapInTime']).dt.total_seconds() / 60

# --- KPI 1: Total Passengers ---
total_passengers = len(df)
with open("static/kpi_total_passengers.txt", "w") as f:
    f.write(str(total_passengers))

# --- KPI 2: Average Trip Duration ---
avg_trip_duration = df['TripDurationMin'].mean()
with open("static/kpi_avg_duration.txt", "w") as f:
    f.write(f"{avg_trip_duration:.2f}")

# --- Chart 1: Ridership by Hour ---
df['tapInHour'] = df['tapInTime'].dt.hour
by_hour = df['tapInHour'].value_counts().sort_index()
plt.figure(figsize=(8, 5))
by_hour.plot(kind='bar', color='skyblue')
plt.title("Passenger Tap-ins by Hour")
plt.xlabel("Hour of Day")
plt.ylabel("Number of Passengers")
plt.tight_layout()
plt.savefig("static/ridership_by_hour.png")
plt.close()

# --- Chart 2: Top 10 Tap-in Stops ---
top_start_stops = df['tapInStopsName'].value_counts().head(10)
plt.figure(figsize=(8, 5))
top_start_stops.plot(kind='barh', color='green')
plt.title("Top 10 Tap-in Stops")
plt.xlabel("Number of Tap-ins")
plt.tight_layout()
plt.savefig("static/top_start_stops.png")
plt.close()

# --- Chart 3: Top 10 Tap-out Stops ---
top_end_stops = df['tapOutStopsName'].value_counts().head(10)
plt.figure(figsize=(8, 5))
top_end_stops.plot(kind='barh', color='orange')
plt.title("Top 10 Tap-out Stops")
plt.xlabel("Number of Tap-outs")
plt.tight_layout()
plt.savefig("static/top_end_stops.png")
plt.close()
