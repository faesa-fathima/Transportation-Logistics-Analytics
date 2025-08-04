import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime

plt.ioff()

# Load the dataset
df = pd.read_csv("logistics_dataset_with_maintenance_required.csv")

# Convert dates
df['Last_Maintenance_Date'] = pd.to_datetime(df['Last_Maintenance_Date'], format='%d-%m-%Y', errors='coerce')

# Convert categoricals
categorical_cols = ['Route_Info', 'Maintenance_Type', 'Brake_Condition', 
                    'Weather_Conditions', 'Road_Conditions']
df[categorical_cols] = df[categorical_cols].astype('category')

# Convert Maintenance_Required to bool
df['Maintenance_Required'] = df['Maintenance_Required'].astype(bool)

# Feature: Load Utilization
df['Load_Utilization'] = df['Actual_Load'] / df['Load_Capacity']

# Feature: Usage per day since last maintenance
today = pd.to_datetime("today").normalize()
df['Days_Since_Maintenance'] = (today - df['Last_Maintenance_Date']).dt.days
df['Usage_per_day'] = df['Usage_Hours'] / df['Days_Since_Maintenance'].replace(0, 1)

# Flag: Urgent Maintenance
df['Urgent_Maintenance_Flag'] = ((df['Predictive_Score'] > 0.2) & 
                                 (df['Failure_History'] > 0)).astype(int)

# --- KPI 1: Maintenance Required Rate ---
maint_rate = df['Maintenance_Required'].mean() * 100
with open("static/kpi_maintenance_rate.txt", "w") as f:
    f.write(f"{maint_rate:.2f}%")

# --- KPI 2: Urgent Maintenance Count ---
urgent_count = df['Urgent_Maintenance_Flag'].sum()
with open("static/kpi_urgent_maintenance_count.txt", "w") as f:
    f.write(str(urgent_count))

# --- Chart 1: Maintenance Required Distribution ---
plt.figure(figsize=(6, 4))
df['Maintenance_Required'].value_counts().plot(kind='bar', color=['green', 'red'])
plt.title("Maintenance Required Distribution")
plt.xticks([0, 1], ['No', 'Yes'], rotation=0)
plt.ylabel("Vehicle Count")
plt.tight_layout()
plt.savefig("static/maintenance_required_dist.png")
plt.close()

# --- Chart 2: Predictive Score vs Load Utilization ---
plt.figure(figsize=(7, 5))
plt.scatter(df['Predictive_Score'], df['Load_Utilization'], alpha=0.5, c=df['Urgent_Maintenance_Flag'], cmap='coolwarm')
plt.colorbar(label="Urgent Maintenance Flag")
plt.title("Predictive Score vs Load Utilization")
plt.xlabel("Predictive Score")
plt.ylabel("Load Utilization")
plt.tight_layout()
plt.savefig("static/predictive_vs_utilization.png")
plt.close()

# --- Chart 3: Usage per Day vs Days Since Maintenance ---
plt.figure(figsize=(8, 5))
plt.scatter(df['Days_Since_Maintenance'], df['Usage_per_day'], alpha=0.6)
plt.title("Usage Rate vs Days Since Last Maintenance")
plt.xlabel("Days Since Last Maintenance")
plt.ylabel("Usage per Day (hrs)")
plt.tight_layout()
plt.savefig("static/usage_vs_days_since_maintenance.png")
plt.close()
