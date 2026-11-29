
"""
Aeron Systems Assignment
Module: Timestamp Integrity Analysis

Purpose:
Investigate timestamp-related data quality issues:
1. Invalid timestamps
2. Duplicate timestamps
3. Duplicate complete rows
4. Clock moving backwards
5. Irregular recording intervals
6. Missing expected observations
"""

import argparse
import pandas as pd

from data_exploration.load_data import load_station_data


# Expected recording interval
EXPECTED_INTERVAL = pd.Timedelta(minutes=10)

# Expected dataset period (UTC)
EXPECTED_START = "2025-03-01 00:00:00"
EXPECTED_END = "2025-04-11 23:50:00"


def analyse_timestamps(station_id, df):

    print("\n" + "=" * 65)
    print(f"TIMESTAMP INTEGRITY ANALYSIS: {station_id}")
    print("=" * 65)

    df = df.copy()

    # Convert timestamp values into datetime format
    df["timestamp_utc"] = pd.to_datetime(
        df["timestamp_utc"],
        errors="coerce",
        utc=True
    )

    # 1. Invalid timestamps
    invalid_count = int(df["timestamp_utc"].isna().sum())

    print("\n1. INVALID TIMESTAMPS")
    print("Invalid timestamps:", invalid_count)

    valid_df = df.dropna(
        subset=["timestamp_utc"]
    ).copy()

    # 2. Duplicate records and timestamps
    duplicate_rows = int(df.duplicated().sum())

    duplicate_mask = valid_df[
        "timestamp_utc"
    ].duplicated(keep=False)

    duplicate_records = valid_df[
        duplicate_mask
    ].sort_values("timestamp_utc")

    duplicate_count = int(
        valid_df["timestamp_utc"].duplicated().sum()
    )

    print("\n2. DUPLICATE RECORDS")
    print("Completely duplicated rows:", duplicate_rows)
    print("Repeated timestamp occurrences:", duplicate_count)

    if not duplicate_records.empty:
        print("\nSample records with repeated timestamps:")
        print(
            duplicate_records.head(10).to_string(index=False)
        )

    # 3. Detect clock movement using original row order
    print("\n3. CHRONOLOGICAL ORDER CHECK")

    original_order = valid_df[
        "timestamp_utc"
    ].reset_index(drop=True)

    time_changes = original_order.diff()

    backward_mask = time_changes < pd.Timedelta(0)

    backward_count = int(backward_mask.sum())

    print("Backward timestamp transitions:", backward_count)

    if backward_count > 0:
        print("\nExamples of backward transitions:")

        for position in backward_mask[
            backward_mask
        ].index[:10]:

            previous_time = original_order.iloc[position - 1]
            current_time = original_order.iloc[position]

            print(
                f"{previous_time} -> {current_time}"
            )

    # 4. Analyse unique timestamps in chronological order
    unique_times = pd.DatetimeIndex(
        valid_df["timestamp_utc"].drop_duplicates()
    ).sort_values()

    time_differences = unique_times.to_series().diff().dropna()

    print("\n4. RECORDING INTERVAL ANALYSIS")

    if not time_differences.empty:

        print("\nMost common intervals:")
        print(time_differences.value_counts().head(5))

        irregular_intervals = time_differences[
            time_differences != EXPECTED_INTERVAL
        ]

        print(
            "\nIntervals different from expected 10 minutes:",
            len(irregular_intervals)
        )

        if not irregular_intervals.empty:
            print("\nSample irregular intervals:")
            print(irregular_intervals.head(10))

    # 5. Identify missing expected timestamps
    print("\n5. MISSING EXPECTED OBSERVATIONS")

    expected_times = pd.date_range(
        start=EXPECTED_START,
        end=EXPECTED_END,
        freq=EXPECTED_INTERVAL,
        tz="UTC"
    )

    actual_times = pd.DatetimeIndex(unique_times)

    missing_times = expected_times.difference(
        actual_times
    )

    print("Expected observations:", len(expected_times))
    print("Unique observed timestamps:", len(actual_times))
    print("Missing expected timestamps:", len(missing_times))

    if len(missing_times) > 0:
        print("\nFirst missing timestamps:")
        print(missing_times[:10].to_list())

    # 6. Identify the largest gaps
    print("\n6. LARGEST RECORDING GAPS")

    if not time_differences.empty:

        largest_gaps = time_differences.sort_values(
            ascending=False
        ).head(5)

        print(largest_gaps)

    # Return results for future reporting
    return {
        "station_id": station_id,
        "total_rows": len(df),
        "invalid_timestamps": invalid_count,
        "duplicate_rows": duplicate_rows,
        "duplicate_timestamps": duplicate_count,
        "backward_transitions": backward_count,
        "irregular_intervals": len(
            time_differences[
                time_differences != EXPECTED_INTERVAL
            ]
        ),
        "missing_expected_timestamps": len(missing_times)
    }


def main():

    parser = argparse.ArgumentParser(
        description="Weather station timestamp integrity analysis"
    )

    parser.add_argument(
        "data_pack_folder",
        help="Path to the extracted dataset folder"
    )

    args = parser.parse_args()

    stations = load_station_data(
        args.data_pack_folder
    )

    all_results = []

    for station_id, df in stations.items():

        result = analyse_timestamps(
            station_id,
            df
        )

        all_results.append(result)

    print("\n" + "=" * 65)
    print("OVERALL TIMESTAMP INTEGRITY SUMMARY")
    print("=" * 65)

    summary = pd.DataFrame(all_results)

    print(summary.to_string(index=False))

    print("\nTimestamp analysis completed successfully!")


if __name__ == "__main__":
    main()
