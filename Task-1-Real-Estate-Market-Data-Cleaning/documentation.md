# Task 1: Real Estate Market Data Cleaning (Excel / Power Query)

## Overview
A data cleaning, transformation, and integration project focused on standardizing a messy, unstructured dataset of property listings for **Manresa Real Estate**. Built as part of the **Growfinix Data Analytics Internship**, this project uses **Power Query** and **Advanced Excel** to turn raw listing data into an analysis-ready master dataset enriched with historical sales records.

**Repository Folder:** [Task-1-Real-Estate-Market-Data-Cleaning](https://github.com/ssharvarii/Growfinix-internship-tasks/tree/main/Task-1-Real-Estate-Market-Data-Cleaning)

---

## Tech Stack
- **Microsoft Excel (Advanced)** — Lookup functions (`XLOOKUP` / `VLOOKUP`), structured tables, and data validation
- **Power Query (Get & Transform)** — Automated ETL workflow for deduplicating, cleaning, and standardizing raw property data

---

## Project Development Workflow

### 1. Data Ingestion & Profiling
- Imported the raw **Manresa Real Estate** property listings dataset alongside historical sales records into Excel using Power Query.
- Audited column quality and distributions to identify duplicate records, missing zip codes, inconsistent text casing, extra whitespace, and mixed data types.

### 2. Data Cleaning in Power Query
- **Deduplication:** Removed duplicate property listing entries to maintain unique, accurate records.
- **Missing Value Handling:** Identified and resolved missing zip codes using consistent imputation/flagging rules to preserve geographic reliability.
- **Text Standardization:** Trimmed leading/trailing spaces, cleaned non-printable characters, and enforced uniform casing (e.g., Proper Case for cities and street names).
- **Data Type Enforcement:** Converted numeric, currency, and date fields to strict types for accurate downstream calculations.

### 3. Data Integration & Enrichment
- Merged the cleaned property listings with **historical sales records** using **`XLOOKUP` / `VLOOKUP`** to attach prior transaction values and sale dates.
- Validated lookup coverage and handled unmatched records cleanly to prevent formula errors (`#N/A`).

### 4. Output & Quality Checks
- Loaded the final transformed table back into Excel for verification.
- Confirmed zero duplicate IDs, standardized formatting across all columns, and reliable lookup mapping across the merged dataset.

---

## Key Outcomes
- Built a **repeatable Power Query cleaning pipeline** that automatically reapplies every transformation step upon refresh when new raw listings are added.
- Delivered a unified, analysis-ready dataset combining active Manresa Real Estate listings with historical sales context.

---

## Folder Structure
```text
Task-1-Real-Estate-Market-Data-Cleaning/
├── README.md                    # Project development & documentation
├── raw_data/                    # Original messy listings & historical sales records (if included)
└── Manresa_Cleaned_Data.xlsx    # Final Excel workbook with Power Query steps & merged table
