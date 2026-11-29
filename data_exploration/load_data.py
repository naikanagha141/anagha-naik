
"""
Aeron Systems Assignment
Module: Data Loading

Purpose:
Load weather station CSV files and inspect
their basic structure.
"""

from pathlib import Path
import argparse
import pandas as pd


def load_station_data(data_pack_path):

    # Locate the weather data folder
    data_folder = Path(data_pack_path) / "data"

    if not data_folder.exists():
        raise FileNotFoundError(
            f"Data folder not found: {data_folder}"
        )

    stations = {}

    # Find all station CSV files
    csv_files = sorted(data_folder.glob("S*.csv"))

    if not csv_files:
        raise FileNotFoundError(
            "No station CSV files were found."
        )

    # Load each station
    for file_path in csv_files:

        station_id = file_path.stem

        df = pd.read_csv(file_path)

        stations[station_id] = df

        print(f"\nStation: {station_id}")
        print(f"Rows: {df.shape[0]}")
        print(f"Columns: {df.shape[1]}")
        print("Column names:", list(df.columns))

    return stations


def main():

    parser = argparse.ArgumentParser(
        description="Load Aeron weather station datasets"
    )

    parser.add_argument(
        "data_pack_folder",
        help="Path to the extracted dataset folder"
    )

    args = parser.parse_args()

    stations = load_station_data(args.data_pack_folder)

    print("\nTotal stations loaded:", len(stations))
    print("\nData loading completed successfully!")


if __name__ == "__main__":
    main()
