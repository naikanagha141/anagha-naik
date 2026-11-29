
"""
Aeron Systems Assignment
Module: Basic Data Analysis

Purpose:
Inspect weather station datasets for:
1. Data types
2. Missing values
3. Duplicate records
4. Duplicate timestamps
5. Statistical summaries
"""

import argparse
import pandas as pd

from data_exploration.load_data import load_station_data


def analyse_station(station_id, df):

    print("\n" + "=" * 60)
    print(f"DATA ANALYSIS: {station_id}")
    print("=" * 60)

    # 1. Convert timestamp into datetime format
    df["timestamp_utc"] = pd.to_datetime(
        df["timestamp_utc"],
        errors="coerce",
        utc=True
    )

    # 2. Display data types
    print("\n1. DATA TYPES")
    print(df.dtypes)

    # 3. Check missing values
    print("\n2. MISSING VALUES")

    missing_values = df.isnull().sum()

    print(missing_values)

    total_missing = missing_values.sum()

    print("Total missing cells:", total_missing)

    # 4. Check duplicate complete rows
    print("\n3. DUPLICATE ROWS")

    duplicate_rows = df.duplicated().sum()

    print("Duplicate rows:", duplicate_rows)

    # 5. Check duplicate timestamps
    print("\n4. DUPLICATE TIMESTAMPS")

    duplicate_timestamps = (
        df["timestamp_utc"].duplicated().sum()
    )

    print("Duplicate timestamps:", duplicate_timestamps)

    # 6. Statistical summary
    print("\n5. STATISTICAL SUMMARY")

    numeric_data = df.select_dtypes(
        include="number"
    )

    print(numeric_data.describe().round(2))

    # Return findings for future use
    return {
        "station_id": station_id,
        "total_rows": len(df),
        "missing_cells": int(total_missing),
        "duplicate_rows": int(duplicate_rows),
        "duplicate_timestamps": int(duplicate_timestamps)
    }


def main():

    parser = argparse.ArgumentParser(
        description="Basic weather station data analysis"
    )

    parser.add_argument(
        "data_pack_folder",
        help="Path to the extracted dataset folder"
    )

    args = parser.parse_args()

    # Load all station datasets
    stations = load_station_data(args.data_pack_folder)

    all_results = []

    # Analyse every station
    for station_id, df in stations.items():

        result = analyse_station(station_id, df)

        all_results.append(result)

    # Final summary
    print("\n" + "=" * 60)
    print("OVERALL DATA QUALITY SUMMARY")
    print("=" * 60)

    summary = pd.DataFrame(all_results)

    print(summary.to_string(index=False))

    print("\nBasic analysis completed successfully!")


if __name__ == "__main__":
    main()
