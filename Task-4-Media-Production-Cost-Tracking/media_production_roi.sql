DROP TABLE IF EXISTS media_projects;

CREATE TABLE media_projects (
    project_id INTEGER PRIMARY KEY,
    project_name TEXT NOT NULL,
    media_format TEXT NOT NULL CHECK (media_format IN ('DSLR Portraits', 'Cinematic Animation')),
    shoot_or_render_cost REAL NOT NULL,
    editing_cost REAL NOT NULL,
    gear_or_software_cost REAL NOT NULL,
    revenue REAL NOT NULL,
    delivery_date TEXT NOT NULL
);

INSERT INTO media_projects VALUES
    (1, 'Editorial Couple Session', 'DSLR Portraits', 3500, 1500, 800, 12000, '2026-01-14'),
    (2, 'Founder LinkedIn Headshots', 'DSLR Portraits', 2500, 1200, 600, 9500, '2026-02-03'),
    (3, 'Indie Brand Lookbook', 'DSLR Portraits', 6000, 2500, 1500, 21000, '2026-03-19'),
    (4, 'Cafe Menu Photography', 'DSLR Portraits', 4000, 1800, 900, 13500, '2026-04-08'),
    (5, 'Graduation Mini-Series', 'DSLR Portraits', 3000, 1400, 700, 10000, '2026-05-22'),
    (6, 'Fintech Launch Teaser', 'Cinematic Animation', 9000, 11000, 4500, 52000, '2026-02-26'),
    (7, '3D Product Explainer', 'Cinematic Animation', 7000, 9500, 4000, 41000, '2026-04-17'),
    (8, 'Music Visualizer Reel', 'Cinematic Animation', 5500, 7500, 3200, 28000, '2026-05-30'),
    (9, 'SaaS Onboarding Film', 'Cinematic Animation', 10500, 13000, 5000, 60000, '2026-07-12'),
    (10, 'Festival Title Sequence', 'Cinematic Animation', 6500, 8000, 3500, 31000, '2026-08-25');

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

SELECT
    media_format,
    ROUND(SUM(shoot_or_render_cost), 2) AS production_cost,
    ROUND(SUM(editing_cost), 2) AS editing_cost,
    ROUND(SUM(gear_or_software_cost), 2) AS gear_software_cost
FROM media_projects
GROUP BY media_format;