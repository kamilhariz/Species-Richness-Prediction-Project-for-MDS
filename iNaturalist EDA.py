# ============================================================
# Exploratory Data Analysis (EDA) for iNaturalist Cleaned Data
# Author: Ahmad Kamil Hariz Bin Harizal
# ============================================================

import os
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns

# -------------------------------
# Inputs & Setup
# -------------------------------
input_file = "S:/PythonScripts/iNaturalist Data/iNaturalist_Cleaned.csv"
output_folder = "S:/PythonScripts/iNaturalist Data/eda plots"

# Create output folder if not exists
os.makedirs(output_folder, exist_ok=True)

# Load dataset
df = pd.read_csv(input_file)

# Convert eventDate to datetime
df["eventDate"] = pd.to_datetime(df["eventDate"], errors="coerce")

# -------------------------------
# General Summaries
# -------------------------------
# Records by Kingdom
plt.figure(figsize=(8, 6))
sns.countplot(data=df, x="kingdom", order=df["kingdom"].value_counts().index, palette="Set2")
plt.title("Records by Kingdom")
plt.xticks(rotation=45)
plt.savefig(os.path.join(output_folder, "records_by_kingdom.png"))
plt.close()

# Records by Order (top 15)
plt.figure(figsize=(10, 6))
top_orders = df["order"].value_counts().head(15).index
sns.countplot(data=df[df["order"].isin(top_phyla)], y="order", order=top_orders, palette="Set3")
plt.title("Top 15 Orders Observed")
plt.savefig(os.path.join(output_folder, "top_orders.png"))
plt.close()

# Top Classes
plt.figure(figsize=(10, 6))
top_classes = df["class"].value_counts().head(15).index
sns.countplot(data=df[df["class"].isin(top_genera)], y="class", order=top_classes, palette="viridis")
plt.title("Top 15 Classes Observed")
plt.savefig(os.path.join(output_folder, "top_classes.png"))
plt.close()

# -------------------------------
# Temporal Trends
# -------------------------------
# Records by Year
plt.figure(figsize=(10, 6))
df["year"] = df["eventDate"].dt.year
sns.countplot(data=df, x="year", palette="coolwarm", order=sorted(df["year"].dropna().unique()))
plt.title("Records by Year")
plt.xticks(rotation=45)
plt.savefig(os.path.join(output_folder, "records_by_year.png"))
plt.close()

# Monthly seasonality
plt.figure(figsize=(10, 6))
df["month"] = df["eventDate"].dt.month
sns.countplot(data=df, x="month", palette="Spectral")
plt.title("Records by Month")
plt.savefig(os.path.join(output_folder, "records_by_month.png"))
plt.close()

# -------------------------------
# Spatial Distribution
# -------------------------------
plt.figure(figsize=(8, 8))
plt.scatter(df["decimalLongitude"], df["decimalLatitude"], alpha=0.2, s=5, c="green")
plt.title("Spatial Distribution of Observations")
plt.xlabel("Longitude")
plt.ylabel("Latitude")
plt.savefig(os.path.join(output_folder, "spatial_distribution.png"))
plt.close()

# -------------------------------
# Data Quality Checks
# -------------------------------
# Coordinate uncertainty distribution
plt.figure(figsize=(10, 6))
sns.histplot(df["coordinateUncertaintyInMeters"].dropna(), bins=50, color="orange", log_scale=(False, True))
plt.title("Distribution of Coordinate Uncertainty (log scale y)")
plt.xlabel("Uncertainty (meters)")
plt.ylabel("Count")
plt.savefig(os.path.join(output_folder, "coordinate_uncertainty.png"))
plt.close()

print(f"EDA plots saved to: {output_folder}")
