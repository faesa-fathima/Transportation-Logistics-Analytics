import pandas as pd
import matplotlib.pyplot as plt
import os

# Disable interactive mode for matplotlib
plt.ioff()

# Load dataset
file_path = "DataCoSupplyChainDataset.csv"
df = pd.read_csv(file_path, encoding="ISO-8859-1", low_memory=False)

# Parse dates
df['order date (DateOrders)'] = pd.to_datetime(df['order date (DateOrders)'], errors='coerce')
df['shipping date (DateOrders)'] = pd.to_datetime(df['shipping date (DateOrders)'], errors='coerce')

# Filter valid rows
df = df.dropna(subset=['order date (DateOrders)', 'shipping date (DateOrders)'])

# Compute shipping duration
df['Days_To_Ship'] = (df['shipping date (DateOrders)'] - df['order date (DateOrders)']).dt.days

# --- Chart 1: Average Days to Ship (KPI only) ---
avg_days_to_ship = df['Days_To_Ship'].mean()
with open("static/kpi_avg_days.txt", "w") as f:
    f.write(f"{avg_days_to_ship:.2f}")

# --- Chart 2: Delay Rate (>3 days) ---
delay_threshold = 3
delay_rate = (df['Days_To_Ship'] > delay_threshold).mean() * 100
with open("static/kpi_delay_rate.txt", "w") as f:
    f.write(f"{delay_rate:.2f}")

# --- Chart 3: Orders by Region ---
if 'Order Region' in df.columns:
    region_counts = df['Order Region'].value_counts()
    plt.figure(figsize=(8, 5))
    region_counts.plot(kind='bar')
    plt.title("Orders by Region")
    plt.xlabel("Region")
    plt.ylabel("Number of Orders")
    plt.tight_layout()
    plt.savefig("static/orders_by_region.png")
    plt.close()
