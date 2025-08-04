import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, accuracy_score, confusion_matrix
import xgboost as xgb

plt.ioff()

# Load dataset
df = pd.read_csv("flights_sample_3m.csv")

# Convert flight date to datetime
df["FL_DATE"] = pd.to_datetime(df["FL_DATE"], dayfirst=True, errors="coerce")

# Define target variable: 1 if delayed > 15 mins
df["Delayed"] = df["ARR_DELAY"].apply(lambda x: 1 if x > 15 else 0)

# Drop rows with missing target or features
features = [
    "CRS_DEP_TIME", "DEP_DELAY", "TAXI_OUT", "DISTANCE", "AIR_TIME", 
    "CRS_ELAPSED_TIME", "ELAPSED_TIME"
]
df = df.dropna(subset=["ARR_DELAY"] + features)

# Split data
X = df[features]
y = df["Delayed"]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Model
model = xgb.XGBClassifier(use_label_encoder=False, eval_metric='logloss')
model.fit(X_train, y_train)

# Predict
y_pred = model.predict(X_test)
acc = accuracy_score(y_test, y_pred)

# Save KPI
with open("static/kpi_flight_delay_accuracy.txt", "w") as f:
    f.write(f"{acc * 100:.2f}%")

# --- Chart 1: Confusion Matrix ---
cm = confusion_matrix(y_test, y_pred)
plt.figure(figsize=(5, 4))
sns.heatmap(cm, annot=True, fmt="d", cmap="Blues", xticklabels=["On Time", "Delayed"], yticklabels=["On Time", "Delayed"])
plt.title("Flight Delay Confusion Matrix")
plt.xlabel("Predicted")
plt.ylabel("Actual")
plt.tight_layout()
plt.savefig("static/flight_delay_confusion_matrix.png")
plt.close()

# --- Chart 2: Feature Importances ---
importances = model.feature_importances_
plt.figure(figsize=(8, 5))
sns.barplot(x=importances, y=features)
plt.title("Feature Importance for Flight Delay Prediction")
plt.tight_layout()
plt.savefig("static/flight_delay_feature_importance.png")
plt.close()

# --- Chart 3: Delay Probability Distribution ---
df["Predicted_Delay"] = model.predict(X)
plt.figure(figsize=(6, 4))
df["Predicted_Delay"].value_counts().plot(kind='bar', color=['green', 'red'])
plt.title("Predicted Delay Distribution")
plt.xticks([0, 1], ['On Time', 'Delayed'], rotation=0)
plt.ylabel("Flights")
plt.tight_layout()
plt.savefig("static/flight_predicted_delay_dist.png")
plt.close()
