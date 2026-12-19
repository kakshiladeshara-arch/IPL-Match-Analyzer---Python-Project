# IPL Match Analyzer

A menu-driven Python mini project that analyses historical Indian Premier League (IPL)
match data using **Pandas, NumPy and Matplotlib**. It examines team performance, the
relationship between winning the toss and winning the match, venue-level outcomes,
Player of the Match awards, and head-to-head records.

## Features

1. Dataset overview: row and column counts, column names, data types, missing values,
   and seasons covered by the downloaded dataset.
2. Team performance: matches played, matches won, and win percentage for each team.
3. Toss analysis: percentage of decided matches won by the toss winner.
4. Venue analysis: venue-specific results grouped by toss decision.
5. Top 10 Player of the Match award winners.
6. Head-to-head record between two teams.
7. Three charts saved in the `charts/` folder.
8. Save a summary report as a TXT file or team-performance table as a CSV file.

Matches without a winner are excluded from win-percentage calculations.

## Charts and their explanations

### 1. Team wins — bar chart

File: `charts/team_wins_bar_chart.png`

The x-axis represents IPL teams and the y-axis represents the number of matches won.
Each bar makes it easy to compare the total wins recorded by each team. A taller bar
indicates more wins in the downloaded dataset.

### 2. Toss winner result — pie chart

File: `charts/toss_result_pie_chart.png`

The pie chart divides matches with a recorded winner into two groups: matches in which
the toss-winning team also won the match, and matches in which it lost. The percentages
show how often the toss winner converted the toss into a match victory. This helps assess
whether winning the toss is associated with winning the match; it does not by itself
prove that the toss caused the result.

### 3. Matches per season — line chart

File: `charts/matches_by_season_line_chart.png`

The x-axis represents the IPL season and the y-axis represents the number of matches
recorded for that season. The line shows how the number of matches changes across
seasons, making increases, decreases, and unusual seasons easier to identify.

## Project structure

```text
ipl-match-analyzer/
├── main.py
├── analyzer.py
├── data_utils.py
├── charts.py
├── requirements.txt
├── README.md
├── .gitignore
└── data/
    └── README.md
```

The `charts/` folder is created automatically when option 7 is selected. Add the generated
PNG files to GitHub if you want the charts visible as repository assets.

## Requirements

- Python 3.9 or newer
- Internet access to download the dataset (not needed when running the program)
- The `matches.csv` file from the IPL Complete Dataset on Kaggle

## Setup and run

1. Clone or download this repository.
2. Download `matches.csv` from Kaggle's IPL Complete Dataset.
3. Put the file at `data/matches.csv`.
4. Open a terminal in the project folder.
5. Install dependencies:

   ```bash
   python -m pip install -r requirements.txt
   ```

6. Run the program:

   ```bash
   python main.py
   ```

7. Choose an option from the menu. Choose `0` to exit.

## Dataset note

The dataset is not included in this repository. It is a third-party Kaggle dataset and
must be downloaded separately. The program reports the actual columns, data types,
missing values and seasons from the user's downloaded copy, rather than assuming a
fixed season range.

The project uses `matches.csv`. `deliveries.csv` is optional and is not needed for the
features implemented here.

## Implementation

- `main.py`: menu and user interaction.
- `analyzer.py`: `IPLAnalyzer` class and analysis methods.
- `data_utils.py`: required-column checks and data cleaning.
- `charts.py`: Matplotlib chart generation.
- `requirements.txt`: required Python packages.

## Limitations and interpretation

Venue analysis uses the toss decision (`bat` or `field`) and the toss winner's result
as a proxy for the toss winner's choice. The matches table does not always provide a
direct, reliable field for the actual first-innings batting team, so this should not be
interpreted as a definitive comparison of every team's batting-first versus fielding-first
record. Team-name aliases are standardised for common historical franchise changes.

## Sample run

See [`EXPECTED_OUTPUT.txt`](EXPECTED_OUTPUT.txt) for sample console output generated using the included demo dataset. The sample PNG charts are in `charts/`.
