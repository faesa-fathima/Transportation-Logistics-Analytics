import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

plt.ioff()

# Load dataset
df = pd.read_csv("supply_chain_leadtime_data.csv", low_memory=False)

# --- Clean & Prepare ---
# Convert timestamp to datetime
df['timestamp'] = pd.to_datetime(df['timestamp'], format='%d-%m-%Y %H:%M', errors='coerce')

# Drop rows with missing critical values
df = df.dropna(subset=['lead_time_days', 'delivery_time_deviation'])

# --- KPI 1: Average Lead Time ---
avg_lead_time = df['lead_time_days'].mean()
with open("static/kpi_avg_lead_time.txt", "w") as f:
    f.write(f"{avg_lead_time:.2f} days")

# --- KPI 2: Average Delivery Deviation ---
avg_dev = df['delivery_time_deviation'].mean()
with open("static/kpi_avg_deviation.txt", "w") as f:
    f.write(f"{avg_dev:.2f} hours")

# --- Chart 1: Lead Time Distribution ---
plt.figure(figsize=(8, 5))
sns.histplot(df['lead_time_days'], bins=30, kde=True)
plt.title("Distribution of Lead Time (Days)")
plt.xlabel("Lead Time (Days)")
plt.tight_layout()
plt.savefig("static/lead_time_distribution.png")
plt.close()

# --- Chart 2: Correlation Heatmap (Top Factors) ---
corr_cols = [
    'fuel_consumption_rate', 'eta_variation_hours', 'traffic_congestion_level',
    'warehouse_inventory_level', 'loading_unloading_time', 'shipping_costs',
    'supplier_reliability_score', 'lead_time_days', 'delivery_time_deviation'
]
corr_matrix = df[corr_cols].corr()

plt.figure(figsize=(10, 8))
sns.heatmap(corr_matrix, annot=True, cmap="coolwarm", fmt=".2f")
plt.title("Correlation with Lead Time & Delivery Deviation")
plt.tight_layout()
plt.savefig("static/lead_time_corr_heatmap.png")
plt.close()

# --- Chart 3: Risk Classification vs Delivery Deviation ---
if 'risk_classification' in df.columns:
    plt.figure(figsize=(8, 5))
    sns.boxplot(data=df, x='risk_classification', y='delivery_time_deviation')
    plt.title("Delivery Time Deviation by Risk Classification")
    plt.xlabel("Risk Classification")
    plt.ylabel("Delivery Deviation (hrs)")
    plt.tight_layout()
    plt.savefig("static/deviation_by_risk_class.png")
    plt.close()
