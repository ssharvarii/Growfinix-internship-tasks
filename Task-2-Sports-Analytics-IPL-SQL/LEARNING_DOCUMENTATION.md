# Learning Documentation & Progress Tracking
## Task 2 – Sports Analytics & Performance Metrics (SQL)

### 1. Project Overview

This project focuses on analysing IPL match and player performance data, with a specific focus on Kolkata Knight Riders (KKR).

The main objective was to use SQL and Python to analyse match results, stadium performance, toss impact, player statistics and match momentum.

The project combines relational database management, SQL querying and data visualization to convert structured sports data into meaningful analytical insights.

### 2. Project Objectives

- Analyse KKR's match performance using IPL data.
- Evaluate stadium-wise match performance and win rates.
- Understand the relationship between toss results and match outcomes.
- Identify top-performing players based on their statistics.
- Study match momentum using advanced SQL queries.
- Present analytical findings through charts and a dashboard.

### 3. Technology Stack

| Technology | Purpose |
|---|---|
| SQLite | Relational database management |
| SQL | Data querying and analysis |
| Python | Executing and automating analysis |
| Pandas | Processing query results and datasets |
| Matplotlib | Creating data visualizations |

### 4. Database Structure

The project uses four relational tables:

- **Teams:** Stores team-related information.
- **Stadiums:** Contains stadium and venue information.
- **Matches:** Stores match details, toss information and results.
- **Player_Performances:** Contains individual player performance statistics.

These tables are used together to perform relational queries and generate insights from the IPL dataset.

### 5. SQL Concepts Learned and Implemented

| SQL Concept | Application |
|---|---|
| SELECT & WHERE | Retrieving and filtering match data |
| JOIN | Combining information from multiple tables |
| GROUP BY | Analysing stadium and team performance |
| Aggregate Functions | Calculating totals, averages and counts |
| CTEs | Structuring complex analytical queries |
| DENSE_RANK() | Ranking player performances |
| LAG() | Comparing performance with previous matches |
| Rolling Average | Analysing match trends |
| Cumulative SUM | Tracking cumulative performance metrics |

### 6. Project Progress Tracking

**Phase 1 – Dataset Exploration**
- Explored the IPL sample dataset.
- Identified the four relational tables.
- Understood the data relationships and analysis requirements.

**Phase 2 – Database and SQL Development**
- Worked with the SQLite database.
- Developed SQL queries using joins and aggregate functions.
- Applied CTEs and window functions for advanced analysis.

**Phase 3 – Sports Performance Analysis**
- Analysed KKR's match results and overall performance.
- Generated stadium-wise performance summaries.
- Examined toss impact on match outcomes.
- Analysed player statistics.
- Studied match momentum using rolling averages and cumulative metrics.

**Phase 4 – Python Integration**
- Used Python to execute the analysis workflow.
- Integrated SQLite with Python.
- Processed analytical results using Pandas.
- Exported results into CSV files.

**Phase 5 – Visualization and Dashboard**
- Created visualizations using Matplotlib.
- Developed a KKR performance dashboard.
- Reviewed and documented the analytical findings.

### 7. Key Findings from the Analysis

Based on the sample dataset used in the project:

- KKR recorded 9 wins across 12 matches, giving a 75% win rate.
- Eden Gardens recorded 6 matches with an 83.33% win rate.
- Toss impact was analysed by comparing toss decisions with match outcomes.
- Venkatesh Iyer recorded 185 runs in the player performance analysis.
- Sunil Narine contributed 118 runs and 7 wickets.
- Andre Russell recorded 91 runs and 5 wickets.

### 8. Project Deliverables

The project repository includes:

- `ipl_kkr_analysis.sql` – SQL queries for sports performance analysis.
- `run_task2_ipl.py` – Python script for executing the analysis.
- `kkr_advanced_dashboard.png` – KKR performance dashboard.
- `kkr_stadium_summary.csv` – Stadium-wise analysis.
- `kkr_match_momentum.csv` – Match momentum analysis.
- `kkr_toss_impact.csv` – Toss impact analysis.
- `kkr_top_players.csv` – Top player performance results.

### 9. Skills and Learning Outcomes

Through this project, I gained practical experience in:

- Relational database design and SQLite.
- Writing basic and advanced SQL queries.
- Using joins, CTEs and window functions.
- Analysing sports performance metrics.
- Integrating SQL with Python.
- Processing and exporting data using Pandas.
- Creating visualizations and dashboards.
- Interpreting data to identify meaningful trends.

### 10. Conclusion

This project provided hands-on experience in applying SQL and Python to sports analytics. It helped strengthen my understanding of relational databases, advanced SQL concepts and data visualization.

By analysing KKR's match performance, player statistics, stadium trends and match momentum, I learned how structured data can be transformed into meaningful insights to support data-driven decision-making.

**Project Status: Completed**
