"""Core analysis class for IPL match data."""
from pathlib import Path
import pandas as pd
import numpy as np

from data_utils import clean_matches, required_columns


class IPLAnalyzer:
    def __init__(self, file_path):
        self.file_path = Path(file_path)
        self.matches = pd.DataFrame()

    def load_data(self):
        raw = pd.read_csv(self.file_path)
        missing_columns = required_columns() - set(raw.columns)
        if missing_columns:
            raise ValueError("Dataset is missing required columns: " +
                             ", ".join(sorted(missing_columns)))
        self.matches = clean_matches(raw)

    def dataset_overview(self):
        print("\n--- DATASET OVERVIEW ---")
        print(f"Rows: {self.matches.shape[0]}")
        print(f"Columns: {self.matches.shape[1]}")
        print("\nColumn names:")
        print(list(self.matches.columns))
        print("\nData types:")
        print(self.matches.dtypes.to_string())
        print("\nMissing values:")
        print(self.matches.isna().sum().to_string())
        seasons = sorted(self.matches["season"].dropna().astype(str).unique())
        print("\nSeasons covered:", ", ".join(seasons) if seasons else "Not available")

    def decided_matches(self):
        return self.matches[self.matches["winner"].notna()].copy()

    def team_performance(self):
        decided = self.decided_matches()
        teams = pd.unique(pd.concat([decided["team1"], decided["team2"]]).dropna())
        rows = []
        for team in sorted(teams):
            played = decided[(decided["team1"] == team) | (decided["team2"] == team)]
            won = int((played["winner"] == team).sum())
            rows.append({
                "Team": team,
                "Played": len(played),
                "Won": won,
                "Win %": round(won / len(played) * 100, 2) if len(played) else 0.0
            })
        return pd.DataFrame(rows).sort_values("Won", ascending=False).reset_index(drop=True)

    def toss_analysis(self):
        decided = self.decided_matches()
        valid = decided[decided["toss_winner"].notna()]
        toss_wins = int((valid["toss_winner"] == valid["winner"]).sum())
        total = len(valid)
        toss_losses = total - toss_wins
        percentage = (toss_wins / total * 100) if total else 0
        return (
            f"Matches with a winner     : {total}\n"
            f"Toss winner won the match : {toss_wins}\n"
            f"Toss winner lost the match: {toss_losses}\n"
            f"Toss winner win percentage: {percentage:.2f}%"
        )

    def venue_analysis(self, venue):
        if not venue:
            raise ValueError("Venue name cannot be empty.")
        venues = self.matches["venue"].dropna().unique()
        match = next((v for v in venues if str(v).casefold() == venue.casefold()), None)
        if match is None:
            suggestions = ", ".join(sorted(map(str, venues))[:12])
            raise ValueError(f"Venue not found. Example available venues: {suggestions}")

        data = self.decided_matches()
        data = data[data["venue"].str.casefold() == str(match).casefold()].copy()
        data = data[data["toss_winner"].notna() & data["toss_decision"].isin(["bat", "field"])]

        # The toss winner's decision identifies which side batted first.
        data["batting_first_team"] = data.apply(
            lambda row: row["toss_winner"]
            if row["toss_decision"] == "bat"
            else (row["team2"] if row["toss_winner"] == row["team1"] else row["team1"]),
            axis=1
        )
        bat_first_wins = int((data["winner"] == data["batting_first_team"]).sum())
        field_first_wins = int(len(data) - bat_first_wins)
        total = len(data)
        bat_pct = bat_first_wins / total * 100 if total else 0
        field_pct = field_first_wins / total * 100 if total else 0
        return (
            f"Venue: {match}\\n"
            f"Matches with a winner and valid toss decision: {total}\\n"
            f"Won batting first : {bat_first_wins} ({bat_pct:.2f}%)\\n"
            f"Won fielding first: {field_first_wins} ({field_pct:.2f}%)"
        )

    def top_players(self, limit=10):
        return (self.matches["player_of_match"].dropna()
                .value_counts().head(limit).rename_axis("Player")
                .reset_index(name="Awards"))

    def head_to_head(self, team_a, team_b):
        teams = set(self.matches["team1"].dropna()) | set(self.matches["team2"].dropna())
        lookup = {str(team).casefold(): team for team in teams}
        a, b = lookup.get(team_a.casefold()), lookup.get(team_b.casefold())
        if a is None or b is None:
            raise ValueError("Team not found. Check the team name in the dataset.")
        if a == b:
            raise ValueError("Please enter two different teams.")
        games = self.matches[
            ((self.matches["team1"] == a) & (self.matches["team2"] == b)) |
            ((self.matches["team1"] == b) & (self.matches["team2"] == a))
        ]
        decided = games[games["winner"].notna()]
        a_wins = int((decided["winner"] == a).sum())
        b_wins = int((decided["winner"] == b).sum())
        no_result = len(games) - len(decided)
        return (f"{a} vs {b}\nMatches played: {len(games)}\n"
                f"{a} won: {a_wins}\n{b} won: {b_wins}\n"
                f"No result / no winner: {no_result}")

    def season_matches(self):
        return (self.matches.dropna(subset=["season"])
                .groupby("season").size().sort_index())

    def save_report(self, filename):
        path = Path(filename)
        if path.suffix.lower() == ".csv":
            self.team_performance().to_csv(path, index=False)
        else:
            with path.open("w", encoding="utf-8") as file:
                file.write("IPL MATCH ANALYZER REPORT\n")
                file.write("========================\n\n")
                file.write("TEAM PERFORMANCE\n")
                file.write(self.team_performance().to_string(index=False))
                file.write("\n\nTOSS ANALYSIS\n")
                file.write(self.toss_analysis())
                file.write("\n\nTOP 10 PLAYER OF THE MATCH WINNERS\n")
                file.write(self.top_players().to_string(index=False))
                file.write("\n")
        print(f"Report saved to {path}")
