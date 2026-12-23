DROP TABLE IF EXISTS player_performances;
DROP TABLE IF EXISTS matches;
DROP TABLE IF EXISTS stadiums;
DROP TABLE IF EXISTS teams;

-- 1. Normalized Relational Schema
CREATE TABLE teams (
    team_id INTEGER PRIMARY KEY,
    team_name TEXT NOT NULL UNIQUE,
    short_code TEXT NOT NULL UNIQUE
);

CREATE TABLE stadiums (
    stadium_id INTEGER PRIMARY KEY,
    stadium_name TEXT NOT NULL UNIQUE,
    city TEXT NOT NULL,
    pitch_type TEXT NOT NULL CHECK (pitch_type IN ('Batting', 'Balanced', 'Spin-Friendly'))
);

CREATE TABLE matches (
    match_id INTEGER PRIMARY KEY,
    season INTEGER NOT NULL,
    match_date TEXT NOT NULL,
    stadium_id INTEGER NOT NULL,
    team1_id INTEGER NOT NULL,
    team2_id INTEGER NOT NULL,
    toss_winner_id INTEGER NOT NULL,
    toss_decision TEXT NOT NULL CHECK (toss_decision IN ('Bat', 'Field')),
    winner_id INTEGER NOT NULL,
    kkr_runs INTEGER NOT NULL,
    kkr_overs REAL NOT NULL,
    opp_runs INTEGER NOT NULL,
    opp_overs REAL NOT NULL,
    FOREIGN KEY (stadium_id) REFERENCES stadiums(stadium_id),
    FOREIGN KEY (team1_id) REFERENCES teams(team_id),
    FOREIGN KEY (team2_id) REFERENCES teams(team_id),
    FOREIGN KEY (toss_winner_id) REFERENCES teams(team_id),
    FOREIGN KEY (winner_id) REFERENCES teams(team_id)
);

CREATE TABLE player_performances (
    perf_id INTEGER PRIMARY KEY,
    match_id INTEGER NOT NULL,
    player_name TEXT NOT NULL,
    role TEXT NOT NULL CHECK (role IN ('Batter', 'Bowler', 'All-Rounder')),
    runs_scored INTEGER DEFAULT 0,
    balls_faced INTEGER DEFAULT 0,
    wickets_taken INTEGER DEFAULT 0,
    FOREIGN KEY (match_id) REFERENCES matches(match_id)
);

-- 2. Seed Data (Example IPL 2024–2025 KKR dataset)
INSERT INTO teams VALUES
    (1, 'Kolkata Knight Riders', 'KKR'),
    (2, 'Mumbai Indians', 'MI'),
    (3, 'Chennai Super Kings', 'CSK'),
    (4, 'Royal Challengers Bengaluru', 'RCB'),
    (5, 'Sunrisers Hyderabad', 'SRH'),
    (6, 'Delhi Capitals', 'DC');

INSERT INTO stadiums VALUES
    (1, 'Eden Gardens', 'Kolkata', 'Balanced'),
    (2, 'Wankhede Stadium', 'Mumbai', 'Batting'),
    (3, 'M. A. Chidambaram Stadium', 'Chennai', 'Spin-Friendly'),
    (4, 'M. Chinnaswamy Stadium', 'Bengaluru', 'Batting'),
    (5, 'Arun Jaitley Stadium', 'Delhi', 'Batting');

INSERT INTO matches VALUES
    (1, 2024, '2024-03-23', 1, 1, 5, 5, 'Field', 1, 208, 20.0, 204, 20.0),
    (2, 2024, '2024-03-29', 4, 4, 1, 1, 'Field', 1, 186, 16.5, 182, 20.0),
    (3, 2024, '2024-04-08', 3, 3, 1, 3, 'Field', 3, 137, 20.0, 141, 17.4),
    (4, 2024, '2024-04-14', 1, 1, 2, 2, 'Field', 1, 198, 20.0, 180, 20.0),
    (5, 2024, '2024-04-21', 1, 1, 4, 4, 'Field', 1, 222, 20.0, 221, 20.0),
    (6, 2024, '2024-04-29', 1, 1, 6, 6, 'Bat',   1, 157, 16.3, 153, 20.0),
    (7, 2024, '2024-05-03', 2, 2, 1, 2, 'Field', 1, 169, 19.5, 145, 18.5),
    (8, 2025, '2025-03-22', 1, 1, 4, 4, 'Field', 4, 174, 20.0, 177, 16.2),
    (9, 2025, '2025-03-31', 2, 2, 1, 2, 'Field', 2, 116, 16.2, 121, 12.5),
    (10, 2025, '2025-04-03', 1, 1, 5, 5, 'Field', 1, 200, 20.0, 120, 16.4),
    (11, 2025, '2025-04-11', 3, 3, 1, 1, 'Field', 1, 107, 10.1, 103, 20.0),
    (12, 2025, '2025-04-29', 5, 6, 1, 6, 'Field', 1, 204, 20.0, 190, 20.0);

INSERT INTO player_performances VALUES
    (1, 1, 'Andre Russell', 'All-Rounder', 64, 25, 2),
    (2, 2, 'Sunil Narine', 'All-Rounder', 47, 22, 1),
    (3, 3, 'Shreyas Iyer', 'Batter', 34, 32, 0),
    (4, 4, 'Venkatesh Iyer', 'Batter', 55, 34, 0),
    (5, 5, 'Andre Russell', 'All-Rounder', 27, 20, 3),
    (6, 6, 'Phil Salt', 'Batter', 68, 33, 0),
    (7, 7, 'Venkatesh Iyer', 'Batter', 70, 52, 0),
    (8, 7, 'Mitchell Starc', 'Bowler', 0, 0, 4),
    (9, 8, 'Ajinkya Rahane', 'Batter', 56, 31, 0),
    (10, 8, 'Varun Chakaravarthy', 'Bowler', 0, 0, 1),
    (11, 9, 'Angkrish Raghuvanshi', 'Batter', 26, 16, 0),
    (12, 10, 'Venkatesh Iyer', 'Batter', 60, 29, 0),
    (13, 10, 'Varun Chakaravarthy', 'Bowler', 0, 0, 3),
    (14, 11, 'Sunil Narine', 'All-Rounder', 44, 18, 3),
    (15, 12, 'Angkrish Raghuvanshi', 'Batter', 44, 32, 0),
    (16, 12, 'Sunil Narine', 'All-Rounder', 27, 16, 3);

-- Query 1: Stadium Summary with NRR Differential & Dense Ranking
WITH kkr_stadium_stats AS (
    SELECT
        s.stadium_name,
        s.city,
        s.pitch_type,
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
    stadium_name,
    city,
    pitch_type,
    matches_played,
    wins,
    losses,
    win_rate_pct,
    avg_kkr_rr,
    avg_opp_rr,
    ROUND(avg_kkr_rr - avg_opp_rr, 2) AS nrr_diff,
    DENSE_RANK() OVER (ORDER BY win_rate_pct DESC, (avg_kkr_rr - avg_opp_rr) DESC) AS stadium_rank
FROM kkr_stadium_stats
ORDER BY stadium_rank, stadium_name;

-- Query 2: Match Momentum (Cumulative Wins, LAG Delta & 3-Match Rolling Run Rate)
WITH kkr_log AS (
    SELECT
        m.match_date,
        m.season,
        s.stadium_name,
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
    match_date,
    season,
    stadium_name,
    opponent,
    result,
    kkr_runs,
    kkr_rr,
    ROUND(kkr_rr - LAG(kkr_rr, 1, kkr_rr) OVER (ORDER BY match_date), 2) AS rr_delta_prev,
    ROUND(AVG(kkr_rr) OVER (ORDER BY match_date ROWS BETWEEN 2 PRECEDING AND CURRENT ROW), 2) AS rolling_3m_rr,
    SUM(win_flag) OVER (ORDER BY match_date ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS cumulative_wins
FROM kkr_log
ORDER BY match_date;

-- Query 3: Toss Impact Analysis
SELECT
    CASE WHEN m.toss_winner_id = kkr.team_id THEN 'Won Toss' ELSE 'Lost Toss' END AS toss_outcome,
    COUNT(*) AS matches,
    SUM(CASE WHEN m.winner_id = kkr.team_id THEN 1 ELSE 0 END) AS wins,
    ROUND((SUM(CASE WHEN m.winner_id = kkr.team_id THEN 1.0 ELSE 0 END) / COUNT(*)) * 100, 2) AS win_rate_pct
FROM matches m
JOIN teams kkr ON kkr.short_code = 'KKR'
WHERE m.team1_id = kkr.team_id OR m.team2_id = kkr.team_id
GROUP BY toss_outcome;

-- Query 4: Top Player Impact Leaderboard
SELECT
    player_name,
    role,
    COUNT(DISTINCT match_id) AS appearances,
    SUM(runs_scored) AS total_runs,
    SUM(wickets_taken) AS total_wickets,
    ROUND(CASE WHEN SUM(balls_faced) > 0 THEN (SUM(runs_scored) * 100.0) / SUM(balls_faced) ELSE 0 END, 2) AS strike_rate
FROM player_performances
GROUP BY player_name, role
ORDER BY total_runs DESC, total_wickets DESC;
