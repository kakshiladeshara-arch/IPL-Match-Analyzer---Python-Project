"""Matplotlib chart creation functions."""
from pathlib import Path
import matplotlib.pyplot as plt


def create_all_charts(analyzer):
    output = Path("charts")
    output.mkdir(exist_ok=True)

    # 1. Bar chart: wins by each team
    performance = analyzer.team_performance().sort_values("Won", ascending=False)
    plt.figure(figsize=(12, 6))
    plt.bar(performance["Team"], performance["Won"])
    plt.title("IPL Matches Won by Each Team")
    plt.xlabel("Team")
    plt.ylabel("Matches Won")
    plt.xticks(rotation=70, ha="right")
    plt.tight_layout()
    plt.savefig(output / "team_wins_bar_chart.png", dpi=300)
    plt.show()
    plt.close()

    # 2. Pie chart: toss winner match outcome
    decided = analyzer.decided_matches()
    valid = decided[decided["toss_winner"].notna()]
    won = int((valid["toss_winner"] == valid["winner"]).sum())
    lost = len(valid) - won
    plt.figure(figsize=(7, 7))
    plt.pie([won, lost], labels=["Toss winner won", "Toss winner lost"],
            autopct="%1.1f%%", startangle=90)
    plt.title("Match Result of the Toss Winner")
    plt.tight_layout()
    plt.savefig(output / "toss_result_pie_chart.png", dpi=300)
    plt.show()
    plt.close()

    # 3. Line chart: matches played in each season
    season_data = analyzer.season_matches()
    plt.figure(figsize=(10, 5))
    plt.plot(season_data.index.astype(str), season_data.values, marker="o")
    plt.title("Number of IPL Matches Played in Each Season")
    plt.xlabel("Season")
    plt.ylabel("Number of Matches")
    plt.xticks(rotation=45)
    plt.grid(True)
    plt.tight_layout()
    plt.savefig(output / "matches_by_season_line_chart.png", dpi=300)
    plt.show()
    plt.close()
