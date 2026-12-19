"""Data loading support and cleaning helpers."""
import pandas as pd

def required_columns():
    return {
        "season", "team1", "team2", "toss_winner", "toss_decision",
        "winner", "player_of_match", "venue"
    }

def clean_matches(data):
    data = data.copy()
    text_columns = [
        "team1", "team2", "toss_winner", "winner",
        "toss_decision", "venue", "player_of_match"
    ]
    for column in text_columns:
        data[column] = data[column].astype("string").str.strip()
        data[column] = data[column].replace({"": pd.NA, "nan": pd.NA, "None": pd.NA})

    # Standardise common historical franchise-name variations.
    team_aliases = {
        "Rising Pune Supergiant": "Rising Pune Supergiants",
        "Delhi Daredevils": "Delhi Capitals",
        "Kings XI Punjab": "Punjab Kings"
    }
    for column in ["team1", "team2", "toss_winner", "winner"]:
        data[column] = data[column].replace(team_aliases)

    data["toss_decision"] = data["toss_decision"].str.lower()
    data["season"] = data["season"].astype("string").str.strip()
    return data
