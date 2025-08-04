import pandas as pd

# Load data
df = pd.read_csv("DataCoSupplyChainDataset.csv", encoding='latin1')


# Rename columns for ease
df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

# Convert dates if needed
df['order_date'] = pd.to_datetime(df['order_date_(dateorders)'], errors='coerce')
df['shipping_date'] = pd.to_datetime(df['shipping_date_(dateorders)'], errors='coerce')

# Calculate shipping delay
df['shipping_delay_days'] = df['days_for_shipping_(real)'] - df['days_for_shipment_(scheduled)']

# Create a lead time label
df['lead_time_status'] = df['shipping_delay_days'].apply(
    lambda x: 'Late' if x > 0 else ('Early' if x < 0 else 'On-Time')
)

# Summary: average delay by region
region_delay_summary = df.groupby('order_region')['shipping_delay_days'].agg(['mean', 'max', 'min'])

# Save cleaned data for Power BI
df.to_csv("cleaned_supply_chain_data.csv", index=False)
region_delay_summary.to_csv("region_shipping_delay_summary.csv")

print("✅ Cleaned data and summary exported for Power BI.")
