"""Menu-driven IPL Match Analyzer."""
from pathlib import Path
import pandas as pd

from analyzer import IPLAnalyzer
from charts import create_all_charts

DATA_FILE = Path("data/matches.csv")


def show_menu():
    print("\n===== IPL MATCH ANALYZER =====")
    print("1. Dataset overview")
    print("2. Team performance")
    print("3. Toss analysis")
    print("4. Venue analysis")
    print("5. Top Player of the Match winners")
    print("6. Head-to-head record")
    print("7. Show charts")
    print("8. Save report")
    print("0. Exit")


def main():
    try:
        analyzer = IPLAnalyzer(DATA_FILE)
        analyzer.load_data()
    except FileNotFoundError:
        print(f"\nDataset not found: {DATA_FILE}")
        print("Download matches.csv from the IPL Complete Dataset on Kaggle")
        print("and place it inside the data folder.")
        return
    except (pd.errors.ParserError, ValueError) as error:
        print(f"Could not read the dataset: {error}")
        return

    print("\nIPL Match Analyzer loaded successfully.")
    print(f"Dataset contains {len(analyzer.matches)} matches.")

    while True:
        show_menu()
        choice = input("Enter your choice: ").strip()

        try:
            if choice == "1":
                analyzer.dataset_overview()
            elif choice == "2":
                print(analyzer.team_performance().to_string(index=False))
            elif choice == "3":
                print(analyzer.toss_analysis())
            elif choice == "4":
                venue = input("Enter venue name: ").strip()
                print(analyzer.venue_analysis(venue))
            elif choice == "5":
                print(analyzer.top_players().to_string(index=False))
            elif choice == "6":
                team_a = input("Enter first team: ").strip()
                team_b = input("Enter second team: ").strip()
                print(analyzer.head_to_head(team_a, team_b))
            elif choice == "7":
                create_all_charts(analyzer)
                print("Charts created in the charts folder.")
            elif choice == "8":
                filename = input("Enter report file name [summary.txt]: ").strip()
                filename = filename or "summary.txt"
                if not filename.lower().endswith((".txt", ".csv")):
                    filename += ".txt"
                analyzer.save_report(filename)
            elif choice == "0":
                print("Thank you for using IPL Match Analyzer.")
                break
            else:
                print("Invalid input. Please enter a number from 0 to 8.")
        except (ValueError, KeyError) as error:
            print(f"Unable to complete this option: {error}")
        except OSError as error:
            print(f"File error: {error}")


if __name__ == "__main__":
    main()
