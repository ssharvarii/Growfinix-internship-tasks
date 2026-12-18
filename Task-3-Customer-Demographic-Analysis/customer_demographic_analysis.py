import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# ---------------------------------------------------------
# 1. Setup & Load Data (or Generate Sample CSV)
# ---------------------------------------------------------
os.makedirs("outputs", exist_ok=True)
plt.style.use("ggplot")

FILE_PATH = "tour_enquiries.csv"

try:
    df = pd.read_csv(FILE_PATH)
    print(f"Loaded dataset successfully: {df.shape[0]} rows, {df.shape[1]} columns")
except FileNotFoundError:
    print(f"'{FILE_PATH}' not found. Generating sample data...")
    np.random.seed(42)
    n = 3000
    destinations = [
        "Goa", "Manali", "Jaipur", "Kerala",
        "Dubai", "Bali", "Leh-Ladakh", "Thailand"
    ]
    df = pd.DataFrame({
        "Enquiry_ID": range(1, n + 1),
        "Age": np.random.randint(18, 68, size=n),
        "Annual_Income": np.random.choice(
            ["<3L", "3L-6L", "6L-10L", "10L-15L", ">15L"],
            size=n,
            p=[0.15, 0.28, 0.27, 0.18, 0.12]
        ),
        "Destination": np.random.choice(
            destinations,
            size=n,
            p=[0.22, 0.18, 0.14, 0.13, 0.10, 0.09, 0.08, 0.06]
        ),
        "Budget": np.random.randint(15000, 150000, size=n)
    })
    df.to_csv(FILE_PATH, index=False)
    print(f"Saved sample dataset ({n} rows) to '{FILE_PATH}'")

# ---------------------------------------------------------
# 2. Exploratory Data Analysis (EDA)
# ---------------------------------------------------------
print("\n--- First 5 Rows ---")
print(df.head())

print("\n--- Dataset Info & Missing Values ---")
print(df.info())
print("\nMissing values per column:")
print(df.isnull().sum())

# Drop rows missing key columns (if any)
df = df.dropna(subset=["Age", "Destination", "Annual_Income"]).copy()

# Create Age Groups (Bins)
age_bins = [17, 25, 35, 45, 55, 70]
age_labels = ["18-25", "26-35", "36-45", "46-55", "56+"]
df["Age_Group"] = pd.cut(df["Age"], bins=age_bins, labels=age_labels)

# Keep income brackets in logical order when using the standard labels
income_order = ["<3L", "3L-6L", "6L-10L", "10L-15L", ">15L"]
if set(df["Annual_Income"].unique()).issubset(set(income_order)):
    df["Annual_Income"] = pd.Categorical(
        df["Annual_Income"], categories=income_order, ordered=True
    )

print("\n--- Summary Statistics ---")
print(df.describe())

# Most Popular Destinations
top_destinations = df["Destination"].value_counts()
print("\n--- Most Popular Travel Destinations ---")
print(top_destinations)

# Grouped Analysis: Age Group & Income Bracket
age_income_group = (
    df.groupby(["Age_Group", "Annual_Income"], observed=False)
    .size()
    .unstack(fill_value=0)
)
print("\n--- Enquiries by Age Group & Income Bracket ---")
print(age_income_group)

# Top Destination per Age Group
top_dest_by_age = (
    df.groupby(["Age_Group", "Destination"], observed=False)
    .size()
    .reset_index(name="Count")
    .sort_values(["Age_Group", "Count"], ascending=[True, False])
    .drop_duplicates("Age_Group")
)
print("\n--- Top Destination per Age Group ---")
print(top_dest_by_age)

# ---------------------------------------------------------
# 3. Visualizations (Matplotlib)
# ---------------------------------------------------------

# Chart 1: Bar Chart — Most Popular Travel Destinations
plt.figure(figsize=(10, 5))
top_destinations.plot(kind="bar", color="steelblue", edgecolor="black")
plt.title("Most Popular Travel Destinations")
plt.xlabel("Destination")
plt.ylabel("Number of Enquiries")
plt.xticks(rotation=30, ha="right")
plt.tight_layout()
plt.savefig("outputs/popular_destinations.png", dpi=150)
plt.show()

# Chart 2: Histogram — Customer Age Distribution
plt.figure(figsize=(8, 5))
plt.hist(df["Age"], bins=15, color="teal", edgecolor="black", alpha=0.8)
plt.title("Distribution of Customer Ages")
plt.xlabel("Age")
plt.ylabel("Frequency (Enquiries)")
plt.tight_layout()
plt.savefig("outputs/age_histogram.png", dpi=150)
plt.show()

# Chart 3: Bar Chart — Enquiries by Age Group
age_counts = df["Age_Group"].value_counts().sort_index()
plt.figure(figsize=(8, 5))
age_counts.plot(kind="bar", color="coral", edgecolor="black")
plt.title("Tour Enquiries by Age Group")
plt.xlabel("Age Group")
plt.ylabel("Number of Enquiries")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("outputs/enquiries_by_age_group.png", dpi=150)
plt.show()

# Chart 4: Bar Chart — Enquiries by Income Bracket
income_counts = df["Annual_Income"].value_counts().sort_index()
plt.figure(figsize=(8, 5))
income_counts.plot(kind="bar", color="mediumseagreen", edgecolor="black")
plt.title("Tour Enquiries by Income Bracket")
plt.xlabel("Annual Income Bracket")
plt.ylabel("Number of Enquiries")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("outputs/enquiries_by_income.png", dpi=150)
plt.show()

# Chart 5: Grouped Bar Chart — Age Group vs Income Bracket
age_income_group.plot(kind="bar", figsize=(10, 6), edgecolor="black")
plt.title("Customer Enquiries: Age Group vs. Income Bracket")
plt.xlabel("Age Group")
plt.ylabel("Number of Enquiries")
plt.xticks(rotation=0)
plt.legend(title="Income Bracket")
plt.tight_layout()
plt.savefig("outputs/age_vs_income_grouped.png", dpi=150)
plt.show()

print("\nAll charts saved successfully in the 'outputs/' folder.")