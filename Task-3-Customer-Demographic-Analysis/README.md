# Task 3: Customer Demographic Analysis

## Overview
Exploratory Data Analysis (EDA) on 3,000 tour enquiries using **Python**, **Pandas**, and **Matplotlib** to identify the most popular travel destinations and analyze customer demographics by age group and annual income bracket.

## Tech Stack
- **Python 3**
- **Pandas** (data loading, cleaning, binning, and grouping)
- **NumPy** (sample dataset generation)
- **Matplotlib** (bar charts and histograms)

## Key Insights
- **Most Popular Destinations:** **Goa** leads with the highest enquiries (~680), followed by **Manali** (~530), **Jaipur** (~465), and **Kerala** (~390). Domestic destinations dominate overall compared to international options like Dubai, Bali, and Thailand.
- **Age Distribution:** Customer ages are fairly evenly spread between 18 and 67, with the **56+** age group generating the highest number of enquiries (~700) and **18–25** the fewest (~480).
- **Income Brackets:** The **3L–6L** (~870) and **6L–10L** (~800) brackets make up the majority of enquiries, while **>15L** has the lowest volume (~335).
- **Age vs. Income:** Across nearly every age group, **3L–6L** is the top income bracket—except in **36–45**, where **6L–10L** slightly edges it out.

## Visualizations
### 1. Most Popular Travel Destinations
![Most Popular Travel Destinations](outputs/popular_destinations.png)

### 2. Customer Age Distribution
![Distribution of Customer Ages](outputs/age_histogram.png)

### 3. Tour Enquiries by Age Group
![Tour Enquiries by Age Group](outputs/enquiries_by_age_group.png)

### 4. Tour Enquiries by Income Bracket
![Tour Enquiries by Income Bracket](outputs/enquiries_by_income.png)

### 5. Age Group vs. Income Bracket
![Age Group vs Income Bracket](outputs/age_vs_income_grouped.png)

## Files in This Folder
- `customer_demographic_analysis.py` — Main Python script for EDA and plotting
- `tour_enquiries.csv` — Dataset containing 3,000 tour enquiries
- `outputs/` — Folder containing all 5 generated PNG charts

## How to Run
```bash
pip install pandas matplotlib numpy
python customer_demographic_analysis.py