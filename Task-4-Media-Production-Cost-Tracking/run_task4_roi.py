from pathlib import Path
import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

BASE_DIR = Path(__file__).resolve().parent
OUT_DIR = BASE_DIR / "outputs"
OUT_DIR.mkdir(exist_ok=True)

sql_text = (BASE_DIR / "media_production_roi.sql").read_text(encoding="utf-8")
conn = sqlite3.connect(":memory:")
conn.executescript(sql_text)

summary_df = pd.read_sql_query(
    """
    SELECT
        media_format,
        COUNT(*) AS projects,
        ROUND(SUM(shoot_or_render_cost + editing_cost + gear_or_software_cost), 2) AS total_cost,
        ROUND(SUM(revenue), 2) AS total_revenue,
        ROUND(SUM(revenue) - SUM(shoot_or_render_cost + editing_cost + gear_or_software_cost), 2) AS net_profit,
        ROUND(
            ((SUM(revenue) - SUM(shoot_or_render_cost + editing_cost + gear_or_software_cost))
            / NULLIF(SUM(shoot_or_render_cost + editing_cost + gear_or_software_cost), 0)) * 100,
            2
        ) AS roi_pct,
        ROUND(AVG(shoot_or_render_cost + editing_cost + gear_or_software_cost), 2) AS avg_cost_per_project
    FROM media_projects
    GROUP BY media_format
    ORDER BY roi_pct DESC;
    """,
    conn,
)

breakdown_df = pd.read_sql_query(
    """
    SELECT
        media_format,
        ROUND(SUM(shoot_or_render_cost), 2) AS production_cost,
        ROUND(SUM(editing_cost), 2) AS editing_cost,
        ROUND(SUM(gear_or_software_cost), 2) AS gear_software_cost
    FROM media_projects
    GROUP BY media_format;
    """,
    conn,
)
conn.close()

print("=== ROI SUMMARY BY MEDIA FORMAT ===")
print(summary_df.to_string(index=False))
print("\n=== COST BREAKDOWN ===")
print(breakdown_df.to_string(index=False))

summary_df.to_csv(OUT_DIR / "media_roi_summary.csv", index=False)
breakdown_df.to_csv(OUT_DIR / "cost_breakdown.csv", index=False)

plt.style.use("seaborn-v0_8-whitegrid")
fig, axes = plt.subplots(1, 2, figsize=(11, 4.5))

axes[0].bar(summary_df["media_format"], summary_df["roi_pct"], color=["#0F766E", "#E07A5F"])
axes[0].set_title("ROI (%) by Media Format")
axes[0].set_ylabel("ROI (%)")

breakdown_plot = breakdown_df.set_index("media_format")
breakdown_plot.plot(kind="bar", stacked=True, ax=axes[1], color=["#1E293B", "#0F766E", "#E07A5F"])
axes[1].set_title("Cost Breakdown by Format")
axes[1].set_ylabel("Cost")
axes[1].tick_params(axis="x", rotation=0)

plt.tight_layout()
plt.savefig(OUT_DIR / "roi_by_format.png", dpi=200)
print("\nSaved CSVs and outputs/roi_by_format.png")