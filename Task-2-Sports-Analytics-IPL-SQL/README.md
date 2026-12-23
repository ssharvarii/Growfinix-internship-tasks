# Task 2: IPL Sports Analytics & Performance Metrics (KKR Edition)

## Overview
An end-to-end SQL and Python sports-analytics project analyzing **Kolkata Knight Riders (KKR)** performance across IPL venues, pitch types, match momentum, toss outcomes, and individual player impact (2024–2025 sample dataset), built as the final project of the **Growfinix Data Analytics Internship**.

This project uses a normalized **4-table relational schema**, modular **Common Table Expressions (CTEs)**, and **SQL window functions** executed completely in memory (`:memory:`) so zero `.db` files are left on disk.

## Tech Stack
- **SQL (SQLite)** — Normalized schema with `CHECK` & `FOREIGN KEY` constraints, CTEs, and window functions (`DENSE_RANK`, `LAG`, rolling `AVG`, cumulative `SUM`)
- **Python 3** — Automated in-memory execution pipeline via `sqlite3`
- **Pandas** — Query-to-DataFrame transformation and multi-CSV export
- **Matplotlib** — 2×2 executive dashboard styled in KKR's signature **Purple (`#3A225D`), Gold (`#D4AF37`), and Charcoal Black (`#1C1C1E`)** palette

## Database Schema (4 Tables)
- `teams` — Team ID, full name, and short code (`KKR`, `MI`, `CSK`, `RCB`, `SRH`, `DC`)
- `stadiums` — Venue name, city, and `pitch_type` (`Batting`, `Balanced`, `Spin-Friendly`)
- `matches` — Season, date, venue FK, toss winner/decision, match winner, and runs/overs for both sides
- `player_performances` — Match-level player appearances, roles (`Batter`, `Bowler`, `All-Rounder`), runs scored, balls faced, and wickets taken

## Analytical Queries Implemented
1. **Stadium Summary & Ranking (`kkr_stadium_summary.csv`)** — Calculates matches played, wins, losses, win rate (%), average run rates, Net Run Rate (NRR) differential (`avg_kkr_rr - avg_opp_rr`), and ranks venues using `DENSE_RANK() OVER (...)`.
2. **Match Momentum (`kkr_match_momentum.csv`)** — Tracks match-by-match run rate, delta from the previous game (`LAG()`), **3-match rolling average run rate** (`ROWS BETWEEN 2 PRECEDING AND CURRENT ROW`), and running `cumulative_wins`.
3. **Toss Impact Analysis (`kkr_toss_impact.csv`)** — Compares KKR's win rate when winning vs. losing the toss.
4. **Player Impact Leaderboard (`kkr_top_players.csv`)** — Aggregates appearances, total runs, total wickets, and safe division-guarded strike rate (`NULLIF` / `CASE`).

## Executive Dashboard
![KKR Performance & Stadium Analytics Dashboard](outputs/kkr_advanced_dashboard.png)

* **Top-Left:** Win Rate (%) by Stadium (KKR Purple)
* **Top-Right:** Net Run Rate Differential — KKR RR minus Opponent RR (Gold = positive, Black = negative)
* **Bottom-Left:** Match-by-Match Run Rate vs. 3-Match Rolling Average
* **Bottom-Right:** Win Rate (%) by Toss Outcome

## Folder Structure
```text
Task-2-Sports-Analytics-IPL-SQL/
├── ipl_kkr_analysis.sql               # 4-table schema, seed data & 4 analytical queries
├── run_task2_ipl.py                   # In-memory SQLite runner, CSV exporter & 2×2 dashboard
├── README.md
└── outputs/
    ├── kkr_stadium_summary.csv        # Venue-level win rate, NRR diff & DENSE_RANK
    ├── kkr_match_momentum.csv         # RR delta (LAG), 3-match rolling avg & cumulative wins
    ├── kkr_toss_impact.csv            # Toss outcome vs. win rate summary
    ├── kkr_top_players.csv            # Player runs, wickets & strike-rate leaderboard
    └── kkr_advanced_dashboard.png     # 2×2 KKR-themed Matplotlib dashboard
