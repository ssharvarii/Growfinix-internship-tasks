# Task 5: Healthcare Patient Admission Trends (EDA)

## Overview
Exploratory Data Analysis (EDA) on 3,000 hospital admissions using **Python**, **Pandas**, **NumPy**, **Matplotlib**, and **Seaborn** to uncover monthly/seasonal visit trends, average length of stay (LOS) by department, and extreme stay outliers using the **IQR rule**.

## Tech Stack
- **Python 3**
- **Pandas** (data cleaning, date parsing, seasonal binning, grouping)
- **NumPy** (sample dataset generation & numerical checks)
- **Seaborn & Matplotlib** (bar charts, before/after IQR boxplots, heatmap)

## Key Insights
- **Seasonal Trends:** Admissions track monthly and seasonal variations across the year, with department-level heatmaps highlighting where demand concentrates.
- **Length of Stay (LOS) by Department:** Departments differ noticeably in mean and median stay duration (for example, higher-acuity/specialty care vs. shorter acute stays).
- **IQR Outlier Handling:** Applying the `1.5 × IQR` rule isolates extreme multi-day stays so summary comparisons aren't skewed by a small tail.

## Visualizations
### 1. Monthly Admissions Trend
![Patient Admissions by Month](outputs/monthly_admissions.png)

### 2. Admissions by Season
![Patient Admissions by Season](outputs/seasonal_admissions.png)

### 3. Average Length of Stay by Department
![Average Length of Stay by Department](outputs/avg_los_by_department.png)

### 4. Boxplot: Before vs. After IQR Filtering
![Before vs After IQR Filtering](outputs/los_iqr_comparison.png)

### 5. Department vs. Season Heatmap
![Admissions Heatmap: Department vs. Season](outputs/dept_season_heatmap.png)

## Files in This Folder
- `healthcare_admission_eda.py` — EDA, IQR outlier detection, and chart-generation script
- `hospital_admissions.csv` — Dataset of 3,000 hospital admissions
- `outputs/` — Generated PNG visualizations

## How to Run
```bash
pip install pandas numpy matplotlib seaborn
python healthcare_admission_eda.py