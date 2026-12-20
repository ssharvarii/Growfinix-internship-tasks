# Task 4: Media Production Cost Tracking & ROI Analysis

## Overview
A SQL- and Python-based financial tracking and ROI analysis comparing **DSLR Portraits** against **Cinematic Animation** projects, built as part of the **Growfinix Data Analytics Internship**. This project categorizes production expenses across three buckets (production/render, editing, and gear/software), calculates format-level profitability and Return on Investment (ROI %), and exports spreadsheet-ready CSV summaries plus a comparison chart.

## Tech Stack
- **SQL (SQLite)** — Schema design with `CHECK` constraints, aggregations (`SUM`, `AVG`, `COUNT`), and `NULLIF` division-safe ROI calculations
- **Python 3** — Automated in-memory pipeline (`sqlite3`) that leaves zero `.db` files on disk
- **Pandas** — Query execution to DataFrames and CSV export
- **Matplotlib** — Side-by-side ROI and stacked cost-breakdown visualizations

## Key Results Summary
Based on the 10 sample projects in `media_production_roi.sql`:

| Media Format | Projects | Total Cost | Total Revenue | Net Profit | ROI (%) | Avg Cost / Project |
|---|---:|---:|---:|---:|---:|---:|
| **DSLR Portraits** | 5 | 29,100.00 | 66,000.00 | 36,900.00 | **126.80%** | 5,820.00 |
| **Cinematic Animation** | 5 | 107,700.00 | 212,000.00 | 104,300.00 | **96.84%** | 21,540.00 |

### Cost Breakdown by Format
| Media Format | Production / Render Cost | Editing Cost | Gear / Software Cost |
|---|---:|---:|---:|
| **DSLR Portraits** | 19,000.00 | 8,400.00 | 4,500.00 |
| **Cinematic Animation** | 38,500.00 | 49,000.00 | 20,200.00 |

### Key Takeaways
- **Higher Efficiency:** DSLR Portraits deliver a stronger **ROI (126.80%)** with significantly lower upfront cost per project (~₹5.8k vs. ~₹21.5k average).
- **Higher Total Profit:** Cinematic Animation generates nearly **3× the net profit** (104,300 vs. 36,900), driven by larger project budgets and revenue.
- **Main Cost Drivers:** In DSLR Portraits, **production/shoot costs** dominate; in Cinematic Animation, **post-production/editing** is the single largest expense bucket.

## Visualization
![ROI and Cost Breakdown by Media Format](outputs/roi_by_format.png)

## Folder Structure
```text
Task-4-Media-Production-Cost-Tracking/
├── media_production_roi.sql      # Table schema, seed data, and ROI/cost queries
├── run_task4_roi.py              # Executes SQL in-memory, exports CSVs & PNG chart
├── README.md
└── outputs/
    ├── cost_breakdown.csv        # Spreadsheet-ready cost category breakdown
    ├── media_roi_summary.csv     # Spreadsheet-ready ROI & profit summary
    └── roi_by_format.png         # Side-by-side ROI % and stacked cost chart
