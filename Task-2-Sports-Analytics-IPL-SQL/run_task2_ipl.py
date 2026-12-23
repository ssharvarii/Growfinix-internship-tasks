from pathlib import Path
import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

BASE_DIR = Path(__file__).resolve().parent
OUT_DIR = BASE_DIR / "outputs"
OUT_DIR.mkdir(exist_ok=True)

sql_text = (BASE_DIR / "ipl_kkr_analysis.sql").read_text(encoding="utf-8")
conn = sqlite3.connect(":memory:")
conn.executescript(sql_text)

stadium_df = pd.read_sql_query("""
WITH kkr_stadium_stats AS (
    SELECT
        s.stadium_name, s.city, s.pitch_type,
        COUNT(*) AS matches_played,
        SUM(CASE WHEN m.winner_id = kkr.team_id THEN 1 ELSE 0 END) AS wins,
        SUM(CASE WHEN m.winner_id != kkr.team_id THEN 1 ELSE 0 END) AS losses,
        ROUND((SUM(CASE WHEN m.winner_id = kkr.team_id THEN 1.0 ELSE 0 END) / COUNT(*)) * 100, 2) AS win_rate_pct,
        ROUND(AVG(m.kkr_runs / NULLIF(m.kkr_overs, 0)), 2) AS avg_kkr_rr,
        ROUND(AVG(m.opp_runs / NULLIF(m.opp_overs, 0)), 2) AS avg_opp_rr
    FROM matches m
    JOIN stadiums s ON m.stadium_id = s.stadium_id
    JOIN teams kkr ON kkr.short_code = 'KKR'
    WHERE m.team1_id = kkr.team_id OR m.team2_id = kkr.team_id
    GROUP BY s.stadium_name, s.city, s.pitch_type
)
SELECT
    stadium_name, city, pitch_type, matches_played, wins, losses,
    win_rate_pct, avg_kkr_rr, avg_opp_rr,
    ROUND(avg_kkr_rr - avg_opp_rr, 2) AS nrr_diff,
    DENSE_RANK() OVER (ORDER BY win_rate_pct DESC, (avg_kkr_rr - avg_opp_rr) DESC) AS stadium_rank
FROM kkr_stadium_stats
ORDER BY stadium_rank, stadium_name;
""", conn)

momentum_df = pd.read_sql_query("""
WITH kkr_log AS (
    SELECT
        m.match_date, m.season, s.stadium_name,
        CASE WHEN m.team1_id = kkr.team_id THEN t2.short_code ELSE t1.short_code END AS opponent,
        CASE WHEN m.winner_id = kkr.team_id THEN 'WIN' ELSE 'LOSS' END AS result,
        m.kkr_runs,
        ROUND(m.kkr_runs / NULLIF(m.kkr_overs, 0), 2) AS kkr_rr,
        CASE WHEN m.winner_id = kkr.team_id THEN 1 ELSE 0 END AS win_flag
    FROM matches m
    JOIN stadiums s ON m.stadium_id = s.stadium_id
    JOIN teams t1 ON m.team1_id = t1.team_id
    JOIN teams t2 ON m.team2_id = t2.team_id
    JOIN teams kkr ON kkr.short_code = 'KKR'
    WHERE m.team1_id = kkr.team_id OR m.team2_id = kkr.team_id
)
SELECT
    match_date, season, stadium_name, opponent, result, kkr_runs, kkr_rr,
    ROUND(kkr_rr - LAG(kkr_rr, 1, kkr_rr) OVER (ORDER BY match_date), 2) AS rr_delta_prev,
    ROUND(AVG(kkr_rr) OVER (ORDER BY match_date ROWS BETWEEN 2 PRECEDING AND CURRENT ROW), 2) AS rolling_3m_rr,
    SUM(win_flag) OVER (ORDER BY match_date ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS cumulative_wins
FROM kkr_log
ORDER BY match_date;
""", conn)

toss_df = pd.read_sql_query("""
SELECT
    CASE WHEN m.toss_winner_id = kkr.team_id THEN 'Won Toss' ELSE 'Lost Toss' END AS toss_outcome,
    COUNT(*) AS matches,
    SUM(CASE WHEN m.winner_id = kkr.team_id THEN 1 ELSE 0 END) AS wins,
    ROUND((SUM(CASE WHEN m.winner_id = kkr.team_id THEN 1.0 ELSE 0 END) / COUNT(*)) * 100, 2) AS win_rate_pct
FROM matches m
JOIN teams kkr ON kkr.short_code = 'KKR'
WHERE m.team1_id = kkr.team_id OR m.team2_id = kkr.team_id
GROUP BY toss_outcome;
""", conn)

players_df = pd.read_sql_query("""
SELECT
    player_name, role,
    COUNT(DISTINCT match_id) AS appearances,
    SUM(runs_scored) AS total_runs,
    SUM(wickets_taken) AS total_wickets,
    ROUND(CASE WHEN SUM(balls_faced) > 0 THEN (SUM(runs_scored) * 100.0) / SUM(balls_faced) ELSE 0 END, 2) AS strike_rate
FROM player_performances
GROUP BY player_name, role
ORDER BY total_runs DESC, total_wickets DESC;
""", conn)
conn.close()

# Export CSVs
stadium_df.to_csv(OUT_DIR / "kkr_stadium_summary.csv", index=False)
momentum_df.to_csv(OUT_DIR / "kkr_match_momentum.csv", index=False)
toss_df.to_csv(OUT_DIR / "kkr_toss_impact.csv", index=False)
players_df.to_csv(OUT_DIR / "kkr_top_players.csv", index=False)

print("=== STADIUM SUMMARY ===\n", stadium_df.to_string(index=False))
print("\n=== MATCH MOMENTUM ===\n", momentum_df.to_string(index=False))
print("\n=== TOSS IMPACT ===\n", toss_df.to_string(index=False))
print("\n=== PLAYER IMPACT ===\n", players_df.to_string(index=False))

# 2x2 KKR-Themed Executive Dashboard (Strict Purple / Gold / Black)
KKR_PURPLE = "#3A225D"
KKR_GOLD = "#D4AF37"
KKR_BLACK = "#1C1C1E"

plt.style.use("seaborn-v0_8-whitegrid")
fig, axes = plt.subplots(2, 2, figsize=(14, 9))
fig.suptitle(
    "KKR Performance & Stadium Analytics Dashboard (2024–2025)",
    fontsize=15,
    fontweight="bold",
    color=KKR_PURPLE,
)

# Panel 1: Win Rate by Stadium
axes[0, 0].barh(stadium_df["stadium_name"], stadium_df["win_rate_pct"], color=KKR_PURPLE)
axes[0, 0].invert_yaxis()
axes[0, 0].set_title("Win Rate (%) by Stadium", fontweight="bold", color=KKR_BLACK)
axes[0, 0].set_xlabel("Win Rate (%)")
axes[0, 0].set_xlim(0, 115)

# Panel 2: NRR Differential by Stadium (strict KKR Gold / Black)
nrr_colors = [KKR_GOLD if v >= 0 else KKR_BLACK for v in stadium_df["nrr_diff"]]
axes[0, 1].barh(stadium_df["stadium_name"], stadium_df["nrr_diff"], color=nrr_colors)
axes[0, 1].axvline(0, color=KKR_BLACK, linewidth=1)
axes[0, 1].invert_yaxis()
axes[0, 1].set_title("Net Run Rate Differential (KKR RR − Opp RR)", fontweight="bold", color=KKR_BLACK)
axes[0, 1].set_xlabel("Runs per Over")

# Panel 3: Match-by-Match RR vs 3-Match Rolling Avg
x = range(1, len(momentum_df) + 1)
axes[1, 0].plot(x, momentum_df["kkr_rr"], marker="o", color=KKR_BLACK, alpha=0.6, label="Match RR")
axes[1, 0].plot(x, momentum_df["rolling_3m_rr"], marker="s", color=KKR_PURPLE, linewidth=2.2, label="3-Match Rolling Avg")
axes[1, 0].set_title("Run Rate Momentum & 3-Match Rolling Average", fontweight="bold", color=KKR_BLACK)
axes[1, 0].set_xlabel("Match #")
axes[1, 0].set_ylabel("Runs per Over")
axes[1, 0].legend()

# Panel 4: Toss Impact
axes[1, 1].bar(toss_df["toss_outcome"], toss_df["win_rate_pct"], color=[KKR_GOLD, KKR_PURPLE], width=0.55)
axes[1, 1].set_title("Win Rate (%) by Toss Outcome", fontweight="bold", color=KKR_BLACK)
axes[1, 1].set_ylabel("Win Rate (%)")
axes[1, 1].set_ylim(0, 110)

plt.tight_layout(rect=[0, 0, 1, 0.96])
plt.savefig(OUT_DIR / "kkr_advanced_dashboard.png", dpi=200)
print("\nSaved 4 CSVs and outputs/kkr_advanced_dashboard.png")
