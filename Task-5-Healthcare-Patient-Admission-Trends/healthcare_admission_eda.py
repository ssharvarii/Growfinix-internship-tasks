import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ---------------------------------------------------------
# 1. Setup & Load Data (or Generate Sample CSV)
# ---------------------------------------------------------
os.makedirs("outputs", exist_ok=True)
sns.set_theme(style="whitegrid")

FILE_PATH = "hospital_admissions.csv"

try:
    df = pd.read_csv(FILE_PATH)
    print(f"Loaded dataset successfully: {df.shape[0]} rows, {df.shape[1]} columns")
except FileNotFoundError:
    print(f"'{FILE_PATH}' not found. Generating sample healthcare dataset...")
    np.random.seed(42)
    n = 3000

    departments = [
        "Emergency", "Cardiology", "Orthopedics",
        "Pediatrics", "General Medicine", "Oncology"
    ]
    dept_probs = [0.24, 0.16, 0.14, 0.15, 0.21, 0.10]

    # Generate dates across a full year with winter/monsoon seasonal bumps
    dates = pd.date_range("2025-01-01", "2025-12-31", freq="D")
    month_weights = np.array([1.25, 1.15, 1.0, 0.9, 0.85, 1.05, 1.25, 1.2, 1.0, 0.95, 1.1, 1.25])
    day_probs = month_weights[dates.month - 1]
    day_probs = day_probs / day_probs.sum()
    admission_dates = np.random.choice(dates, size=n, p=day_probs)

    chosen_depts = np.random.choice(departments, size=n, p=dept_probs)
    base_los = {
        "Emergency": 2.2,
        "Cardiology": 5.5,
        "Orthopedics": 4.8,
        "Pediatrics": 3.1,
        "General Medicine": 4.0,
        "Oncology": 6.8,
    }
    los = np.array([
        max(1.0, np.random.gamma(shape=2.2, scale=base_los[d] / 2.2))
        for d in chosen_depts
    ])

    # Inject realistic high-stay outliers (~2% of records)
    outlier_idx = np.random.choice(n, size=int(0.02 * n), replace=False)
    los[outlier_idx] = los[outlier_idx] * np.random.uniform(3.0, 5.0, size=len(outlier_idx))

    df = pd.DataFrame({
        "Admission_ID": [f"ADM-{i:05d}" for i in range(1, n + 1)],
        "Admission_Date": pd.to_datetime(admission_dates).strftime("%Y-%m-%d"),
        "Department": chosen_depts,
        "Age": np.random.randint(1, 90, size=n),
        "Length_of_Stay_Days": np.round(los, 1),
    })
    df.to_csv(FILE_PATH, index=False)
    print(f"Saved sample dataset ({n} rows) to '{FILE_PATH}'")

# ---------------------------------------------------------
# 2. Cleaning & Feature Engineering
# ---------------------------------------------------------
df["Admission_Date"] = pd.to_datetime(df["Admission_Date"], errors="coerce")
df = df.dropna(subset=["Admission_Date", "Department", "Length_of_Stay_Days"]).copy()
df["Length_of_Stay_Days"] = pd.to_numeric(df["Length_of_Stay_Days"], errors="coerce")
df = df.dropna(subset=["Length_of_Stay_Days"]).copy()

df["Month"] = df["Admission_Date"].dt.month
df["Month_Name"] = df["Admission_Date"].dt.strftime("%b")
month_order = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
df["Month_Name"] = pd.Categorical(df["Month_Name"], categories=month_order, ordered=True)

def map_season(m):
    if m in [12, 1, 2]:
        return "Winter"
    if m in [3, 4, 5]:
        return "Summer"
    if m in [6, 7, 8, 9]:
        return "Monsoon"
    return "Post-Monsoon"

df["Season"] = df["Month"].apply(map_season)
season_order = ["Winter", "Summer", "Monsoon", "Post-Monsoon"]
df["Season"] = pd.Categorical(df["Season"], categories=season_order, ordered=True)

# ---------------------------------------------------------
# 3. EDA: Seasonal Trends & Dept Length of Stay
# ---------------------------------------------------------
print("\n--- Dataset Overview ---")
print(df.head())
print("\nMissing values:\n", df.isnull().sum())

monthly_admissions = df.groupby("Month_Name", observed=False).size()
seasonal_admissions = df.groupby("Season", observed=False).size()

print("\n--- Admissions by Season ---")
print(seasonal_admissions)

dept_los_summary = (
    df.groupby("Department")["Length_of_Stay_Days"]
    .agg(Admissions="count", Mean_LOS="mean", Median_LOS="median", Std_LOS="std")
    .round(2)
    .sort_values("Mean_LOS", ascending=False)
)
print("\n--- Average Length of Stay (Days) by Department ---")
print(dept_los_summary)

# ---------------------------------------------------------
# 4. Outlier Detection & Handling (IQR Rule)
# ---------------------------------------------------------
q1 = df["Length_of_Stay_Days"].quantile(0.25)
q3 = df["Length_of_Stay_Days"].quantile(0.75)
iqr = q3 - q1
lower_bound = q1 - 1.5 * iqr
upper_bound = q3 + 1.5 * iqr

outliers = df[
    (df["Length_of_Stay_Days"] < lower_bound) | (df["Length_of_Stay_Days"] > upper_bound)
]
df_clean = df[
    (df["Length_of_Stay_Days"] >= lower_bound) & (df["Length_of_Stay_Days"] <= upper_bound)
].copy()

print("\n--- IQR Outlier Summary (Length_of_Stay_Days) ---")
print(f"Q1: {q1:.2f} | Q3: {q3:.2f} | IQR: {iqr:.2f}")
print(f"Bounds: [{lower_bound:.2f}, {upper_bound:.2f}]")
print(f"Outliers detected: {len(outliers)} ({len(outliers)/len(df)*100:.2f}%)")
print(f"Mean LOS (Raw): {df['Length_of_Stay_Days'].mean():.2f} days")
print(f"Mean LOS (After IQR Filtering): {df_clean['Length_of_Stay_Days'].mean():.2f} days")

# ---------------------------------------------------------
# 5. Visualizations (Seaborn + Matplotlib)
# ---------------------------------------------------------

# Chart 1: Monthly & Seasonal Admission Trends
plt.figure(figsize=(10, 5))
sns.barplot(x=monthly_admissions.index, y=monthly_admissions.values, color="steelblue")
plt.title("Patient Admissions by Month (Seasonal Trend)")
plt.xlabel("Month")
plt.ylabel("Number of Admissions")
plt.tight_layout()
plt.savefig("outputs/monthly_admissions.png", dpi=150)
plt.close()

# Chart 2: Admissions by Season
plt.figure(figsize=(8, 5))
sns.barplot(x=seasonal_admissions.index, y=seasonal_admissions.values, palette="crest")
plt.title("Patient Admissions by Season")
plt.xlabel("Season")
plt.ylabel("Number of Admissions")
plt.tight_layout()
plt.savefig("outputs/seasonal_admissions.png", dpi=150)
plt.close()

# Chart 3: Average Length of Stay by Department
plt.figure(figsize=(10, 5))
sns.barplot(
    data=dept_los_summary.reset_index(),
    x="Department",
    y="Mean_LOS",
    palette="viridis",
)
plt.title("Average Length of Stay (Days) by Department")
plt.xlabel("Department")
plt.ylabel("Mean Length of Stay (Days)")
plt.xticks(rotation=20, ha="right")
plt.tight_layout()
plt.savefig("outputs/avg_los_by_department.png", dpi=150)
plt.close()

# Chart 4: Boxplot Before vs After IQR Filtering
fig, axes = plt.subplots(1, 2, figsize=(13, 5))
sns.boxplot(data=df, x="Department", y="Length_of_Stay_Days", ax=axes[0], color="#f28e8e")
axes[0].set_title("Before IQR Filtering (With Outliers)")
axes[0].tick_params(axis="x", rotation=25)

sns.boxplot(data=df_clean, x="Department", y="Length_of_Stay_Days", ax=axes[1], color="#74c69d")
axes[1].set_title("After IQR Filtering (Outliers Removed)")
axes[1].tick_params(axis="x", rotation=25)

plt.tight_layout()
plt.savefig("outputs/los_iqr_comparison.png", dpi=150)
plt.close()

# Chart 5: Heatmap — Admissions by Department & Season
dept_season = df.pivot_table(
    index="Department", columns="Season", values="Admission_ID", aggfunc="count", observed=False
)
plt.figure(figsize=(9, 5))
sns.heatmap(dept_season, annot=True, fmt="d", cmap="YlGnBu")
plt.title("Admissions Heatmap: Department vs. Season")
plt.xlabel("Season")
plt.ylabel("Department")
plt.tight_layout()
plt.savefig("outputs/dept_season_heatmap.png", dpi=150)
plt.close()

print("\nAll Task 5 charts saved in 'outputs/'.")