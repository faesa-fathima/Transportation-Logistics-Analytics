import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

plt.ioff()

# Load data
df = pd.read_csv("iot_edge_computing_public_management.csv")

# Parse timestamp
df['timestamp'] = pd.to_datetime(df['timestamp'], format="%d-%m-%Y %H:%M", errors='coerce')

# Drop rows with bad timestamps or missing critical info
df = df.dropna(subset=['timestamp', 'latitude', 'longitude', 'traffic_pattern'])

# Extract time features
df['hour'] = df['timestamp'].dt.hour
df['weekday'] = df['timestamp'].dt.day_name()

# Traffic weights
traffic_weights = {
    'Clear': 1,
    'Moderate': 2,
    'Heavy': 3,
    'Jam': 4
}
df['traffic_weight'] = df['traffic_pattern'].map(traffic_weights)

# --- KPI 1: Avg. Traffic Weight ---
avg_traffic = df['traffic_weight'].mean()
with open("static/kpi_avg_traffic_weight.txt", "w") as f:
    f.write(f"{avg_traffic:.2f}")

# --- KPI 2: Most Congested Hour ---
congested_hour = df.groupby('hour')['traffic_weight'].mean().idxmax()
with open("static/kpi_peak_hour.txt", "w") as f:
    f.write(f"{congested_hour}:00")

# --- Chart 1: Traffic Pattern Distribution ---
plt.figure(figsize=(6, 4))
df['traffic_pattern'].value_counts().plot(kind='bar', color='orange')
plt.title("Traffic Pattern Distribution")
plt.ylabel("Count")
plt.tight_layout()
plt.savefig("static/traffic_pattern_dist.png")
plt.close()

# --- Chart 2: Hourly Traffic Congestion ---
plt.figure(figsize=(8, 5))
df.groupby('hour')['traffic_weight'].mean().plot(kind='line', marker='o')
plt.title("Average Traffic Congestion by Hour")
plt.xlabel("Hour of Day")
plt.ylabel("Avg. Traffic Weight")
plt.grid(True)
plt.tight_layout()
plt.savefig("static/hourly_traffic_congestion.png")
plt.close()

# --- Chart 3: Weekday vs Traffic Congestion ---
plt.figure(figsize=(8, 5))
sns.boxplot(data=df, x='weekday', y='traffic_weight', order=[
    'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday'
])
plt.title("Traffic Congestion by Weekday")
plt.xlabel("Weekday")
plt.ylabel("Traffic Weight")
plt.tight_layout()
plt.savefig("static/weekday_traffic_boxplot.png")
plt.close()
