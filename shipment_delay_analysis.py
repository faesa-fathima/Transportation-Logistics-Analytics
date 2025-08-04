import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

plt.ioff()

# Load data
df = pd.read_csv("supply_chain_leadtime_data.csv", low_memory=False)

# --- Convert timestamp ---
df['timestamp'] = pd.to_datetime(df['timestamp'], format='%d-%m-%Y %H:%M', errors='coerce')

# --- Drop rows missing delay or location info ---
df = df.dropna(subset=['delay_probability', 'vehicle_gps_latitude', 'vehicle_gps_longitude'])

# --- KPI 1: Avg Delay Probability ---
avg_delay_prob = df['delay_probability'].mean()
with open("static/kpi_avg_delay_probability.txt", "w") as f:
    f.write(f"{avg_delay_prob:.2%}")

# --- KPI 2: Most Common Risk Classification ---
top_risk = df['risk_classification'].value_counts().idxmax()
with open("static/kpi_top_risk_class.txt", "w") as f:
    f.write(f"{top_risk}")

# --- Chart 1: Delay Probability Over Time ---
plt.figure(figsize=(10, 5))
df_sorted = df.sort_values("timestamp")
plt.plot(df_sorted['timestamp'], df_sorted['delay_probability'], color='red')
plt.title("Delay Probability Over Time")
plt.xlabel("Time")
plt.ylabel("Delay Probability")
plt.tight_layout()
plt.savefig("static/delay_probability_over_time.png")
plt.close()

# --- Chart 2: Delay Probability vs Disruption Score ---
plt.figure(figsize=(8, 5))
sns.scatterplot(data=df, x='disruption_likelihood_score', y='delay_probability', hue='risk_classification')
plt.title("Delay Probability vs Disruption Likelihood")
plt.tight_layout()
plt.savefig("static/delay_vs_disruption.png")
plt.close()

# --- Chart 3: Heatmap of Delay Factors ---
delay_cols = [
    'delay_probability', 'disruption_likelihood_score', 'customs_clearance_time',
    'fatigue_monitoring_score', 'cargo_condition_status', 'delivery_time_deviation'
]
heatmap_data = df[delay_cols].corr()
plt.figure(figsize=(8, 6))
sns.heatmap(heatmap_data, annot=True, cmap='YlGnBu', fmt=".2f")
plt.title("Correlation of Delay-Related Factors")
plt.tight_layout()
plt.savefig("static/delay_factor_correlation.png")
plt.close()
