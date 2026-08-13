import requests
import json
import os
from pathlib import Path

# API Key
API_KEY = "dReEomixjrhFFPp3W0LMbYRAb5rJnzdqYWaTXLbQ"

# Headers
headers = {
    "accept": "application/json",
    "x-api-key": API_KEY
}

# Create folder for JSON files
Path("json_data").mkdir(exist_ok=True)

# All endpoints
endpoints = {
    "competition_info_2553":
        "https://api.sportradar.com/tennis/trial/v3/en/competitions/sr%3Acompetition%3A2553/info.json",

    "competition_seasons_2555":
        "https://api.sportradar.com/tennis/trial/v3/en/competitions/sr%3Acompetition%3A2555/seasons.json",

    "competitions":
        "https://api.sportradar.com/tennis/trial/v3/en/competitions.json",

    "category_3_competitions":
        "https://api.sportradar.com/tennis/trial/v3/en/categories/sr%3Acategory%3A3/competitions.json",

    "merge_mappings":
        "https://api.sportradar.com/tennis/trial/v3/en/competitors/merge_mappings.json",

    "competitor_profile_157754":
        "https://api.sportradar.com/tennis/trial/v3/en/competitors/sr%3Acompetitor%3A157754/profile.json",

    "competitor_summaries_157754":
        "https://api.sportradar.com/tennis/trial/v3/en/competitors/sr%3Acompetitor%3A157754/summaries.json",

    "versus_summary":
        "https://api.sportradar.com/tennis/trial/v3/en/competitors/sr%3Acompetitor%3A225050/versus/sr%3Acompetitor%3A119248/summaries.json",

    "complexes":
        "https://api.sportradar.com/tennis/trial/v3/en/complexes.json",

    "schedule_2025_05_17":
        "https://api.sportradar.com/tennis/trial/v3/en/schedules/2025-05-17/summaries.json",

    "doubles_competitions_played":
        "https://api.sportradar.com/tennis/trial/v3/en/competitors/sr%3Acompetitor%3A89320/doubles_competitions_played.json",

    "double_rankings":
        "https://api.sportradar.com/tennis/trial/v3/en/double_competitors_rankings.json",

    "double_race_rankings":
        "https://api.sportradar.com/tennis/trial/v3/en/double_competitors_race_rankings.json",

    "live_summaries":
        "https://api.sportradar.com/tennis/trial/v3/en/schedules/live/summaries.json",

    "live_timelines":
        "https://api.sportradar.com/tennis/trial/v3/en/schedules/live/timelines.json",

    "live_timelines_delta":
        "https://api.sportradar.com/tennis/trial/v3/en/schedules/live/timelines_delta.json",

    "race_rankings":
        "https://api.sportradar.com/tennis/trial/v3/en/race_rankings.json",

    "rankings":
        "https://api.sportradar.com/tennis/trial/v3/en/rankings.json",

    "season_competitors":
        "https://api.sportradar.com/tennis/trial/v3/en/seasons/sr%3Aseason%3A120983/competitors.json",

    "season_info":
        "https://api.sportradar.com/tennis/trial/v3/en/seasons/sr%3Aseason%3A120983/info.json",

    "season_stages":
        "https://api.sportradar.com/tennis/trial/v3/en/seasons/sr%3Aseason%3A120983/stages_groups_cup_rounds.json",

    "season_probabilities":
        "https://api.sportradar.com/tennis/trial/v3/en/seasons/sr%3Aseason%3A120983/probabilities.json",

    "season_standings":
        "https://api.sportradar.com/tennis/trial/v3/en/seasons/sr%3Aseason%3A111566/standings.json",

    "season_summaries":
        "https://api.sportradar.com/tennis/trial/v3/en/seasons/sr%3Aseason%3A120983/summaries.json",

    "all_seasons":
        "https://api.sportradar.com/tennis/trial/v3/en/seasons.json"
}


def fetch_and_save(name, url):
    try:
        print(f"Fetching: {name}")

        response = requests.get(url, headers=headers, timeout=30)
        response.raise_for_status()

        data = response.json()

        file_path = f"json_data/{name}.json"

        with open(file_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4)

        print(f"Saved -> {file_path}")

    except Exception as e:
        print(f"Error in {name}: {e}")


for name, url in endpoints.items():
    fetch_and_save(name, url)

print("\nAll API data downloaded.")