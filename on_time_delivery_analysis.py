import pandas as pd
import matplotlib.pyplot as plt

plt.ioff()

# Load the dataset
df = pd.read_csv('amazon_delivery.csv')

# Convert Order_Date
df['Order_Date'] = pd.to_datetime(df['Order_Date'], errors='coerce')

# Convert Order_Time and Pickup_Time safely
df['Order_Time'] = pd.to_datetime(df['Order_Time'], format='%H:%M:%S', errors='coerce').dt.time
df['Pickup_Time'] = pd.to_datetime(df['Pickup_Time'], format='%H:%M:%S', errors='coerce').dt.time

# Drop rows with missing datetime info
df = df.dropna(subset=['Order_Date', 'Order_Time', 'Pickup_Time', 'Delivery_Time'])

# Combine into full datetime
df['order_datetime'] = df.apply(lambda row: pd.Timestamp.combine(row['Order_Date'], row['Order_Time']), axis=1)
df['pickup_datetime'] = df.apply(lambda row: pd.Timestamp.combine(row['Order_Date'], row['Pickup_Time']), axis=1)
df['delivery_datetime'] = df['pickup_datetime'] + pd.to_timedelta(df['Delivery_Time'], unit='m')

# Delivery duration
df['delivery_duration'] = (df['delivery_datetime'] - df['pickup_datetime']).dt.total_seconds() / 60

# Flag on-time: deliveries ≤ 150 mins
df['on_time'] = df['Delivery_Time'] <= 150

# --- KPI 1: On-time Delivery Rate ---
on_time_rate = df['on_time'].mean() * 100
with open("static/kpi_on_time_rate.txt", "w") as f:
    f.write(f"{on_time_rate:.2f}%")

# --- KPI 2: Average Delivery Time ---
avg_time = df['Delivery_Time'].mean()
with open("static/kpi_avg_delivery_time.txt", "w") as f:
    f.write(f"{avg_time:.2f} mins")

# --- Chart 1: Delivery Time Distribution ---
plt.figure(figsize=(8, 5))
df['Delivery_Time'].plot(kind='hist', bins=30, color='skyblue')
plt.title("Delivery Time Distribution")
plt.xlabel("Delivery Time (minutes)")
plt.tight_layout()
plt.savefig("static/delivery_time_distribution.png")
plt.close()

# --- Chart 2: On-Time vs Delayed Count ---
plt.figure(figsize=(6, 5))
df['on_time'].value_counts().plot(kind='bar', color=['green', 'red'])
plt.title("On-Time vs Delayed Deliveries")
plt.xticks([0, 1], ['Delayed', 'On-Time'], rotation=0)
plt.ylabel("Number of Deliveries")
plt.tight_layout()
plt.savefig("static/on_time_vs_delayed.png")
plt.close()

# --- Chart 3: On-Time Rate by Vehicle Type (if available) ---
if 'Vehicle' in df.columns:
    on_time_by_vehicle = df.groupby('Vehicle')['on_time'].mean() * 100
    plt.figure(figsize=(8, 5))
    on_time_by_vehicle.sort_values().plot(kind='bar', color='purple')
    plt.title("On-Time Delivery Rate by Vehicle Type")
    plt.xlabel("Vehicle Type")
    plt.ylabel("On-Time Rate (%)")
    plt.tight_layout()
    plt.savefig("static/on_time_by_vehicle.png")
    plt.close()
