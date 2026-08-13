import os
import mysql.connector
import pandas as pd
from sqlalchemy import create_engine
from sqlalchemy.engine import URL

# ==========================
# Database Connection
# ==========================

DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "Ritamnath@13",
    "database": "tennis_analytics"
}

OUTPUT_FOLDER = "query_outputs"
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

print("Connecting to MySQL...")

conn = mysql.connector.connect(**DB_CONFIG)

print("Connected Successfully!")

connection_url = URL.create(
    drivername="mysql+mysqlconnector",
    username=DB_CONFIG["user"],
    password=DB_CONFIG["password"],
    host=DB_CONFIG["host"],
    database=DB_CONFIG["database"]
)

engine = create_engine(connection_url)

# ==========================
# SQL Queries
# ==========================

queries = {

# ==========================
# COMPETITIONS
# ==========================

"01_competitions_with_category.csv": """
SELECT
    c.competition_id,
    c.competition_name,
    cat.category_name
FROM competitions c
JOIN categories cat
ON c.category_id = cat.category_id;
""",

"02_competition_count_per_category.csv": """
SELECT
    cat.category_name,
    COUNT(c.competition_id) AS total_competitions
FROM competitions c
JOIN categories cat
ON c.category_id = cat.category_id
GROUP BY cat.category_name;
""",

"03_doubles_competitions.csv": """
SELECT *
FROM competitions
WHERE LOWER(type)='doubles';
""",

"04_specific_category.csv": """
SELECT
    c.competition_id,
    c.competition_name,
    cat.category_name
FROM competitions c
JOIN categories cat
ON c.category_id=cat.category_id
WHERE cat.category_name='ATP';
""",

"05_parent_subcompetitions.csv": """
SELECT
    p.competition_name AS parent_competition,
    c.competition_name AS sub_competition
FROM competitions c
JOIN competitions p
ON c.parent_id=p.competition_id;
""",

"06_competition_type_distribution.csv": """
SELECT
    cat.category_name,
    c.type,
    COUNT(*) AS total
FROM competitions c
JOIN categories cat
ON c.category_id=cat.category_id
GROUP BY cat.category_name,c.type;
""",

"07_top_level_competitions.csv": """
SELECT *
FROM competitions
WHERE parent_id IS NULL
OR parent_id='';
""",


# ==========================
# VENUES
# ==========================

"08_venues_with_complex.csv": """
SELECT
    v.venue_name,
    c.complex_name
FROM venues v
JOIN complexes c
ON v.complex_id=c.complex_id;
""",

"09_venue_count_per_complex.csv": """
SELECT
    c.complex_name,
    COUNT(v.venue_id) AS total_venues
FROM complexes c
LEFT JOIN venues v
ON c.complex_id=v.complex_id
GROUP BY c.complex_name;
""",

"10_venues_in_chile.csv": """
SELECT *
FROM venues
WHERE country_name='CHILE';
""",

"11_venue_timezones.csv": """
SELECT
    venue_name,
    timezone
FROM venues;
""",

"12_complexes_with_multiple_venues.csv": """
SELECT
    c.complex_name,
    COUNT(v.venue_id) AS total_venues
FROM complexes c
JOIN venues v
ON c.complex_id=v.complex_id
GROUP BY c.complex_name
HAVING COUNT(v.venue_id)>1;
""",

"13_venues_grouped_by_country.csv": """
SELECT
    country_name,
    COUNT(*) AS total_venues
FROM venues
GROUP BY country_name;
""",

"14_venues_for_nacional.csv": """
SELECT
    v.*
FROM venues v
JOIN complexes c
ON v.complex_id=c.complex_id
WHERE c.complex_name='Nacional';
""",


# ==========================
# COMPETITORS
# ==========================

"15_competitors_with_rank_points.csv": """
SELECT
    c.name,
    r.rank,
    r.points
FROM competitors c
JOIN competitor_rankings r
ON c.competitor_id=r.competitor_id
ORDER BY r.rank;
""",

"16_top5_competitors.csv": """
SELECT
    c.name,
    r.rank,
    r.points
FROM competitors c
JOIN competitor_rankings r
ON c.competitor_id=r.competitor_id
WHERE r.rank<=5
ORDER BY r.rank;
""",

"17_stable_rank_competitors.csv": """
SELECT
    c.name,
    r.rank,
    r.movement
FROM competitors c
JOIN competitor_rankings r
ON c.competitor_id=r.competitor_id
WHERE r.movement=0;
""",

"18_total_points_croatia.csv": """
SELECT
    c.country,
    SUM(r.points) AS total_points
FROM competitors c
JOIN competitor_rankings r
ON c.competitor_id=r.competitor_id
WHERE c.country='Croatia'
GROUP BY c.country;
""",

"19_competitors_per_country.csv": """
SELECT
    country,
    COUNT(*) AS total_competitors
FROM competitors
GROUP BY country;
""",

"20_highest_points_current_week.csv": """
SELECT
    c.name,
    r.rank,
    r.points
FROM competitors c
JOIN competitor_rankings r
ON c.competitor_id=r.competitor_id
ORDER BY r.points DESC;
"""

}

# ==========================
# Execute Queries
# ==========================

for file_name, query in queries.items():

    df = pd.read_sql(query, engine)

    output_path = os.path.join(OUTPUT_FOLDER, file_name)

    df.to_csv(output_path, index=False)

    print(f"{file_name} exported.")

conn.close()

print("\nAll queries executed successfully.")