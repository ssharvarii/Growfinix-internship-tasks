# 🏠 Task 1: Real Estate Market Data Cleaning

![Excel](https://img.shields.io/badge/Microsoft_Excel-217346?style=for-the-badge&logo=microsoft-excel&logoColor=white)
![Power Query](https://img.shields.io/badge/Power_Query-ETL-blue?style=for-the-badge)

## 📌 Project Overview

This project was developed as part of the **Growfinix Data Analytics Internship**.

The objective is to clean, standardize, and integrate a raw property listings dataset using **Microsoft Excel**, **Power Query**, and **XLOOKUP**.

The project uses a synthetic dataset representing property listings in Manresa, Spain, for educational and demonstration purposes.

---

## 🎯 Objectives

- Convert raw property records into a structured Excel table.
- Import data into Power Query Editor.
- Remove duplicate property records.
- Identify and handle missing ZIP codes.
- Preserve leading zeros in ZIP codes.
- Standardize inconsistent text formatting.
- Integrate historical sales records using `XLOOKUP`.
- Prepare a clean, analysis-ready dataset.

---

## 🛠️ Technologies Used

- Microsoft Excel
- Power Query Editor
- `XLOOKUP`
- GitHub

---

## 📊 Dataset Summary

| Metric | Before Cleaning | After Cleaning |
|---|---:|---:|
| Total Records | 12 | 10 |
| Duplicate Records | 2 | 0 |
| Missing ZIP Codes | 3 | 3 marked as Unknown |
| Text Formatting | Inconsistent | Standardized |
| Historical Sales Data | Separate | Integrated |

---

## 🔄 Project Methodology

### 1. Data Preparation

- Created two worksheets:
  - `Raw_Property_Data`
  - `Historical_Sales`
- Converted the raw property dataset into an Excel table named `PropertyListings`.
- Imported the dataset into Power Query Editor.

![Power Query Import](screenshots/01_power_query_imported.png)

### 2. Data Type Correction and Duplicate Removal

- Set the `ZIP_Code` column to Text to preserve leading zeros.
- Identified duplicate records for `P001` and `P004`.
- Removed duplicates using the `Property_ID` column.
- Reduced the dataset from 12 records to 10 unique properties.

![Duplicates Removed](screenshots/02_duplicates_removed.png)

### 3. Missing ZIP Code Handling

- Identified missing ZIP codes for `P002`, `P006`, and `P010`.
- Marked unavailable ZIP codes as `Unknown` rather than assigning unverified values.
- Retained all valid property records.

![ZIP Codes Handled](screenshots/03_zip_codes_handled.png)

### 4. Text Standardization

- Standardized the `City` and `Property_Type` columns.
- Used `Trim` to remove unnecessary whitespace.
- Applied consistent capitalization to categorical values.

![Text Standardized](screenshots/04_standardized_text.png)

### 5. Historical Sales Data Integration

- Loaded the cleaned dataset back into Excel.
- Used `Property_ID` as the common identifier.
- Integrated historical sales prices using `XLOOKUP`.

```excel
=XLOOKUP([@[Property_ID]],Table2[Property_ID],Table2[Sale_Price_EUR],"No Prior Sale")
```

The lookup retrieves the corresponding historical sale price for each property.

![Data Integration](screenshots/05_lookup_merged_data.png)
---

## 💡 Key Learnings

- Data cleaning and preprocessing
- Duplicate record identification and removal
- Missing value handling
- Data type management
- Text standardization
- Data integration using XLOOKUP
- Non-destructive ETL using Power Query
- Project documentation using GitHub

---

## 📁 Repository Structure

```text
Task-1-Real-Estate-Market-Data-Cleaning/
├── README.md
├── Real_Estate_Data.xlsx
└── screenshots/
    ├── 01_power_query_imported.png
    ├── 02_duplicates_removed.png
    ├── 03_zip_codes_handled.png
    ├── 04_standardized_text.png
    └── 05_lookup_merged_data.png
```
- **Workbook:** [Real_Estate_Data.xlsx](./Real_Estate_Data.xlsx)
---

## 📈 Conclusion

This project demonstrates how raw and inconsistent property data can be transformed into a structured, analysis-ready dataset using Microsoft Excel and Power Query.

---

## 👩‍💻 Author

**Sharvari Bhosale**

Electronics and Telecommunication Engineering Student
