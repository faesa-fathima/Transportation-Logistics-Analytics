import pandas as pd
import matplotlib.pyplot as plt
import re

plt.ioff()

# Load the raw semicolon-separated CSV
df = pd.read_csv("Last Mile Delivery.csv", sep=';', header=None, engine='python')

# Flatten entire DataFrame into a single string
all_text = ' '.join(df.astype(str).fillna('').values.flatten())

# ✅ Improved regex to match more flexible lat/lon formats (e.g., comma, tab, or space)
latlon_matches = re.findall(r'(-?\d+\.\d+)[,\s\t]+(-?\d+\.\d+)', all_text)

# Remove duplicates and convert to DataFrame
unique_coords = list(set(latlon_matches))
df_coords = pd.DataFrame(unique_coords, columns=['Latitude', 'Longitude'])

# ✅ Ensure numeric and drop any invalid entries
df_coords['Latitude'] = pd.to_numeric(df_coords['Latitude'], errors='coerce')
df_coords['Longitude'] = pd.to_numeric(df_coords['Longitude'], errors='coerce')
df_coords.dropna(subset=['Latitude', 'Longitude'], inplace=True)

# Optional sanity check
print(f"✅ Total coordinate pairs extracted: {len(df_coords)}")
print(df_coords.head())

# --- Plot: Delivery Points ---
plt.figure(figsize=(8, 6))
plt.scatter(df_coords['Longitude'], df_coords['Latitude'], alpha=0.6, edgecolors='k', s=10)
plt.title("Last Mile Delivery Coordinates")
plt.xlabel("Longitude")
plt.ylabel("Latitude")
plt.grid(True)
plt.tight_layout()
plt.savefig("static/last_mile_delivery_map.png")
plt.close()
