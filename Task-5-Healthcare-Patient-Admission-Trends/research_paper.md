# Exploratory Data Analysis of Healthcare Patient Admission Trends: Seasonal Patterns, Department Length of Stay, and Statistical Outlier Mitigation

**Author:** Sharvari Bhosale  
**Affiliation:** Data Analytics Internship, Growfinix Technology  
**Repository:** [Task-5-Healthcare-Patient-Admission-Trends](https://github.com/ssharvarii/Growfinix-internship-tasks/tree/main/Task-5-Healthcare-Patient-Admission-Trends)  
**Tools & Technologies:** Python 3, Pandas, Seaborn  

---

## Abstract
Hospitals generate high-volume operational data daily, yet raw admission logs often contain extreme anomalies and unsegmented trends that obscure resource-planning decisions. This study presents an Exploratory Data Analysis (EDA) of a public healthcare patient admission dataset using Python, Pandas, and Seaborn. The analysis focuses on three core operational dimensions: (1) identifying seasonal and monthly fluctuations in patient admission volumes, (2) calculating the Average Length of Stay (ALOS) across hospital departments, and (3) applying the Interquartile Range (IQR) statistical method to detect and mitigate extreme length-of-stay outliers. Results demonstrate how statistical outlier handling yields more reliable department-level averages for staffing, bed-capacity planning, and operational forecasting.

**Keywords:** Healthcare Analytics, Exploratory Data Analysis (EDA), Average Length of Stay (ALOS), Seasonal Trends, Interquartile Range (IQR), Outlier Detection, Python, Pandas, Seaborn.

---

## 1. Introduction
Efficient hospital administration relies on accurate visibility into patient inflow and bed utilization. Unanticipated seasonal surges—such as winter respiratory spikes or monsoon-related illnesses—can strain emergency and inpatient departments if historical patterns are not analyzed systematically. Similarly, **Average Length of Stay (ALOS)** serves as a critical key performance indicator (KPI) for evaluating clinical efficiency and capacity turnover. However, raw healthcare datasets frequently exhibit right-skewed distributions due to rare, prolonged ICU stays or data-entry errors, which artificially inflate simple arithmetic means.

This paper documents the end-to-end analytical methodology developed for **Task 5** of the Growfinix Technology Data Analytics Internship, available in the [Task-5-Healthcare-Patient-Admission-Trends](https://github.com/ssharvarii/Growfinix-internship-tasks/tree/main/Task-5-Healthcare-Patient-Admission-Trends) folder, demonstrating how programmatic EDA with Python, Pandas, and Seaborn transforms raw hospital admission records into reliable, actionable insights.

---

## 2. Objectives
The primary objectives of this study are:
1. To ingest, inspect, and clean a public healthcare dataset tracking hospital patient admissions.
2. To uncover temporal and **seasonal trends** in patient visit frequency across months, quarters, and admission periods.
3. To compute and compare the **Average Length of Stay (ALOS)** across distinct hospital departments.
4. To identify, quantify, and treat statistical outliers in length-of-stay records using the **Interquartile Range (IQR)** rule.
5. To visualize distributions, seasonal curves, and department-level comparisons using **Seaborn**.

---

## 3. Methodology

### 3.1 Tech Stack & Environment
- **Python 3:** Core analytical scripting environment.
- **Pandas:** DataFrame ingestion, datetime parsing, feature engineering (calculating length of stay), missing-value handling, and grouped aggregations.
- **Seaborn:** High-level statistical data visualization (boxplots for outlier detection, line/bar plots for seasonal admission trends, and comparative department charts).

### 3.2 Data Preprocessing & Feature Engineering
1. **Ingestion & Auditing:** Loaded the raw CSV dataset into Pandas and inspected schema, data types, missing values, and duplicate records.
2. **Datetime Parsing:** Converted admission and discharge date columns into standard `datetime` objects using `pd.to_datetime()`.
3. **Length of Stay Calculation:** Derived the `length_of_stay` (in days) metric as:
   $$\text{Length of Stay} = \text{Discharge Date} - \text{Admission Date}$$
4. **Temporal Feature Extraction:** Extracted `month`, `quarter`, and `season` attributes from admission dates to enable multi-scale trend aggregation.

### 3.3 Statistical Outlier Detection (IQR Rule)
Because healthcare length-of-stay data is commonly right-skewed, the **Interquartile Range (IQR)** method was applied rather than a mean/standard-deviation threshold, ensuring robustness against extreme values:

1. Compute the first quartile ($Q_1$, 25th percentile) and third quartile ($Q_3$, 75th percentile).
2. Calculate the interquartile range:
   $$\text{IQR} = Q_3 - Q_1$$
3. Define the lower and upper statistical fences:
   $$\text{Lower Bound} = Q_1 - 1.5 \times \text{IQR}$$
   $$\text{Upper Bound} = Q_3 + 1.5 \times \text{IQR}$$
4. Flag any record falling outside $[\text{Lower Bound}, \text{Upper Bound}]$ as an outlier. Depending on the analytical view, outliers were either filtered or capped (Winsorized) to assess their impact on department-level ALOS.

### 3.4 Exploratory Visualization
Using Seaborn, the following statistical visualizations were constructed:
- **Seasonal Trend Plot:** Line and bar charts tracking monthly and quarterly patient admission volumes.
- **Outlier Diagnostic Boxplots:** Side-by-side boxplots of `length_of_stay` before and after IQR filtering across departments.
- **Department ALOS Comparison:** Bar charts comparing mean and median length of stay per department to highlight operational variation.

---

## 4. Analytical Findings & Discussion
*(Note: Update the bracketed values below with the exact figures from your script output if you want to include dataset-specific numbers.)*

### 4.1 Seasonal Admission Patterns
- Temporal aggregation revealed distinct fluctuations in hospital admissions across the calendar year, with peak demand occurring during **[Insert Peak Month/Season]** and lowest volume during **[Insert Lowest Month/Season]**.
- Recognizing these recurring peaks supports proactive shift scheduling, triage staffing, and inventory preparedness ahead of high-volume quarters.

### 4.2 Department-Level Length of Stay (ALOS)
- Raw length-of-stay distributions exhibited notable right-skewness across specialized departments, confirming the presence of extreme stays.
- Highest typical ALOS was observed in **[Insert Department]**, while **[Insert Department]** recorded the shortest average turnaround time.

### 4.3 Impact of IQR Outlier Mitigation
- Applying the $1.5 \times \text{IQR}$ threshold isolated **[Insert Count / %]** extreme records outside the normal distribution bounds.
- Comparing pre-cleaned vs. post-IQR averages demonstrated that removing/capping extreme values reduced distortion in department-level means, aligning the mean more closely with the median and providing a more representative operational baseline.

---

## 5. Limitations
- **Dataset Scope:** Public healthcare datasets may lack granular clinical severity indicators (e.g., comorbidity scores or procedure codes), which legitimately drive longer stays.
- **Statistical vs. Clinical Outliers:** An IQR outlier represents a statistical anomaly, not necessarily a data-entry error; in clinical decision-making, prolonged stays should be retained in separate long-tail reporting rather than discarded unconditionally.

---

## 6. Conclusion & Practical Recommendations
This Exploratory Data Analysis illustrates how Python, Pandas, and Seaborn can systematically convert raw hospital admission records into clear operational insights. By pairing temporal trend analysis with robust **IQR-based outlier mitigation**, healthcare analysts can avoid skewed averages and produce more dependable **ALOS** benchmarks.

**Recommendations:**
1. **Dynamic Staffing:** Align nursing and bed-allocation schedules with identified seasonal admission peaks.
2. **Dual Reporting:** Report both **trimmed/IQR-filtered ALOS** (for typical operational planning) and **raw outlier counts** (for monitoring complex, high-acuity cases).
3. **Automated Monitoring:** Integrate this Python/Pandas pipeline into a recurring reporting workflow to flag sudden spikes in admission volume or length of stay.

---

## 7. References
1. McKinney, W. (2010). *Data Structures for Statistical Computing in Python*. Proceedings of the 9th Python in Science Conference.
2. Waskom, M. L. (2021). *Seaborn: Statistical Data Visualization*. Journal of Open Source Software, 6(60), 3021.
3. Tukey, J. W. (1977). *Exploratory Data Analysis*. Addison-Wesley.
