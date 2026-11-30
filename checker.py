
import sys
import pandas as pd
from pathlib import Path


# Required weather station columns
REQUIRED_COLUMNS = [
    "timestamp_utc",
    "temp_c",
    "rh_pct",
    "pressure_hpa",
    "wind_kmh",
    "wind_dir_deg",
    "rain_mm",
    "ghi_wm2"
]

# Required output columns
FLAG_COLUMNS = [
    "station_id",
    "channel",
    "start_utc",
    "end_utc",
    "issue",
    "action",
    "note"
]

# Broad physical screening limits, not calibration limits
PHYSICAL_LIMITS = {
    "temp_c": (-90, 60),
    "rh_pct": (0, 100),
    "pressure_hpa": (300, 1100),
    "wind_kmh": (0, None),
    "wind_dir_deg": (0, 360),
    "rain_mm": (0, None),
    "ghi_wm2": (0, None)
}


def add_flag(flags, station_id, channel, start, end,
             issue, action, note):
    """Add one detected data-quality issue."""

    flags.append({
        "station_id": station_id,
        "channel": channel,
        "start_utc": start,
        "end_utc": end,
        "issue": issue,
        "action": action,
        "note": note
    })


def load_station_data(data_folder):
    """Load and validate all station CSV files."""

    csv_folder = data_folder / "data"

    if not csv_folder.is_dir():
        csv_folder = data_folder

    station_files = sorted(csv_folder.glob("S*.csv"))

    if not station_files:
        print("Error: No station CSV files found.")
        sys.exit(1)

    station_data = {}

    for file_path in station_files:
        station_id = file_path.stem

        try:
            df = pd.read_csv(file_path)
        except Exception as error:
            print(f"Error reading {file_path.name}: {error}")
            continue

        missing_columns = [
            column for column in REQUIRED_COLUMNS
            if column not in df.columns
        ]

        if missing_columns:
            print(
                f"Warning: {station_id} is missing columns: "
                f"{missing_columns}"
            )
            continue

        df["timestamp_utc"] = pd.to_datetime(
            df["timestamp_utc"],
            errors="coerce",
            utc=True
        )

        station_data[station_id] = df

        print(
            f"Loaded {station_id}: "
            f"{len(df)} rows, {len(df.columns)} columns"
        )

    if not station_data:
        print("Error: No valid station files could be loaded.")
        sys.exit(1)

    return station_data


def check_invalid_timestamps(station_data, flags):
    """Find missing or invalid timestamps."""

    print("\nChecking invalid timestamps...")

    for station_id, df in station_data.items():

        invalid_rows = df[df["timestamp_utc"].isna()]

        for row_index in invalid_rows.index:
            add_flag(
                flags,
                station_id,
                "timestamp_utc",
                "Unknown",
                "Unknown",
                "Invalid or missing timestamp",
                "exclude",
                f"Timestamp could not be parsed at CSV row "
                f"{row_index + 2}."
            )

        print(
            f"{station_id}: {len(invalid_rows)} invalid timestamps"
        )


def check_duplicate_timestamps(station_data, flags):
    """
    Find repeated timestamps with different observations.

    Exact duplicate rows are handled separately by
    check_duplicate_rows(), so they are not flagged twice here.
    """

    print("\nChecking duplicate timestamps...")

    for station_id, df in station_data.items():

        valid_df = df[df["timestamp_utc"].notna()]

        duplicate_timestamps = (
            valid_df.loc[
                valid_df["timestamp_utc"].duplicated(keep=False),
                "timestamp_utc"
            ]
            .drop_duplicates()
            .sort_values()
        )

        flagged_count = 0

        for timestamp in duplicate_timestamps:

            group = valid_df[
                valid_df["timestamp_utc"] == timestamp
            ]

            # Skip timestamps where all observations are identical.
            if len(group.drop_duplicates(
                subset=REQUIRED_COLUMNS
            )) == 1:
                continue

            timestamp_text = timestamp.isoformat()

            add_flag(
                flags,
                station_id,
                "timestamp_utc",
                timestamp_text,
                timestamp_text,
                "Duplicate timestamp with different observations",
                "keep",
                f"This timestamp occurs {len(group)} times "
                "with different observations. Review the records "
                "before deciding which one, if any, should be excluded."
            )

            flagged_count += 1

        print(
            f"{station_id}: "
            f"{flagged_count} non-identical duplicate timestamps"
        )


def check_duplicate_rows(station_data, flags):
    """Find completely identical weather observations."""

    print("\nChecking completely duplicated rows...")

    for station_id, df in station_data.items():

        duplicate_mask = df.duplicated(keep=False)
        duplicate_rows = df[duplicate_mask]

        duplicate_groups = duplicate_rows.groupby(
            REQUIRED_COLUMNS,
            dropna=False
        )

        for _, group in duplicate_groups:

            timestamp = group["timestamp_utc"].iloc[0]

            if pd.isna(timestamp):
                timestamp_text = "Unknown"
            else:
                timestamp_text = timestamp.isoformat()

            add_flag(
                flags,
                station_id,
                "all",
                timestamp_text,
                timestamp_text,
                "Completely duplicated weather observation",
                "exclude",
                f"{len(group)} identical copies were found. "
                "Retain one copy and exclude the extra duplicate copies."
            )

        print(
            f"{station_id}: "
            f"{len(duplicate_rows)} rows involved in exact duplicates"
        )


def check_missing_observations(station_data, flags):
    """Find missing observations in the regular recording timeline."""

    print("\nChecking missing observations and time gaps...")

    for station_id, df in station_data.items():

        timestamps = (
            df["timestamp_utc"]
            .dropna()
            .drop_duplicates()
            .sort_values()
        )

        if len(timestamps) < 2:
            print(
                f"{station_id}: Not enough timestamps to check gaps"
            )
            continue

        differences = timestamps.diff().dropna()

        interval_seconds = (
            differences.dt.total_seconds()
            .round()
            .astype(int)
        )

        normal_interval = interval_seconds[
            interval_seconds > 0
        ].mode()

        if normal_interval.empty:
            print(
                f"{station_id}: Could not determine recording interval"
            )
            continue

        interval_seconds = int(normal_interval.iloc[0])
        interval = pd.Timedelta(seconds=interval_seconds)

        expected_timestamps = pd.date_range(
            start=timestamps.min(),
            end=timestamps.max(),
            freq=interval
        )

        actual_timestamps = pd.DatetimeIndex(timestamps)

        missing_timestamps = expected_timestamps.difference(
            actual_timestamps
        )

        if len(missing_timestamps) > 0:

            missing_series = pd.Series(missing_timestamps)

            group_number = (
                missing_series.diff() != interval
            ).cumsum()

            for _, gap in missing_series.groupby(group_number):

                gap_start = gap.iloc[0]
                gap_end = gap.iloc[-1]
                missing_count = len(gap)

                add_flag(
                    flags,
                    station_id,
                    "all",
                    gap_start.isoformat(),
                    gap_end.isoformat(),
                    "Missing observations",
                    "keep",
                    f"{missing_count} expected observations "
                    "are missing. "
                    f"Normal recording interval: {interval_seconds} "
                    "seconds. Missing weather values cannot be "
                    "reconstructed reliably."
                )

        print(
            f"{station_id}: "
            f"{len(missing_timestamps)} missing observations"
        )


def check_physical_limits(station_data, flags):
    """Find readings outside broad physical screening limits."""

    print("\nChecking physical sensor limits...")

    for station_id, df in station_data.items():

        for channel, (lower_limit, upper_limit) in PHYSICAL_LIMITS.items():

            values = pd.to_numeric(
                df[channel],
                errors="coerce"
            )

            invalid_mask = values.notna()

            if lower_limit is not None:
                invalid_mask &= values < lower_limit

            if upper_limit is not None:
                invalid_mask |= (
                    values.notna() & (values > upper_limit)
                )

            invalid_rows = df[invalid_mask]

            for row_index, row in invalid_rows.iterrows():

                timestamp = row["timestamp_utc"]

                if pd.isna(timestamp):
                    timestamp_text = "Unknown"
                else:
                    timestamp_text = timestamp.isoformat()

                value = values.loc[row_index]

                add_flag(
                    flags,
                    station_id,
                    channel,
                    timestamp_text,
                    timestamp_text,
                    "Reading outside broad physical limits",
                    "exclude",
                    f"Observed value: {value}. "
                    f"Screening range: {lower_limit} to "
                    f"{upper_limit if upper_limit is not None else 'no upper limit'}. "
                    "Review the sensor reading before using it."
                )

            print(
                f"{station_id} - {channel}: "
                f"{len(invalid_rows)} readings outside limits"
            )


def check_timestamp_order(station_data, flags):
    """Detect timestamps moving backwards in original CSV order."""

    print("\nChecking timestamp order...")

    for station_id, df in station_data.items():

        timestamps = df["timestamp_utc"]
        backwards_count = 0

        for position in range(1, len(timestamps)):

            previous_time = timestamps.iloc[position - 1]
            current_time = timestamps.iloc[position]

            if pd.isna(previous_time) or pd.isna(current_time):
                continue

            if current_time < previous_time:

                backwards_count += 1

                add_flag(
                    flags,
                    station_id,
                    "timestamp_utc",
                    current_time.isoformat(),
                    previous_time.isoformat(),
                    "Timestamp sequence moves backwards",
                    "keep",
                    f"CSV row {position + 2} has timestamp "
                    f"{current_time.isoformat()}, earlier than the "
                    f"previous row timestamp {previous_time.isoformat()}. "
                    "Investigate logger clock reset or file ordering."
                )

        print(
            f"{station_id}: "
            f"{backwards_count} backwards timestamp transitions"
        )


def add_investigation_flags(data_folder, station_data, flags):
    """
    Add evidence-based findings from the station metadata,
    GPS records, weather observations and maintenance investigation.
    """

    print("\nAdding investigation-based findings...")

    # 1. S04: Suspicious rainfall readings on 2 April 2025
    s04 = station_data.get("S04")

    if s04 is not None:
        suspicious_times = [
            "2025-04-02T16:10:00+00:00",
            "2025-04-02T16:20:00+00:00",
            "2025-04-02T16:30:00+00:00"
        ]

        for timestamp_text in suspicious_times:
            timestamp = pd.Timestamp(timestamp_text)

            matching = s04[s04["timestamp_utc"] == timestamp]

            if not matching.empty:
                value = matching["rain_mm"].iloc[0]

                if pd.notna(value) and value >= 10:
                    add_flag(
                        flags,
                        "S04",
                        "rain_mm",
                        timestamp.isoformat(),
                        timestamp.isoformat(),
                        "Suspicious isolated rainfall spike",
                        "exclude",
                        f"Rainfall reading was {value} mm. "
                        "Three consecutive high readings occurred "
                        "only at S04. Other stations showed no rainfall "
                        "at this time, and temperature, humidity and "
                        "solar radiation did not show a matching rain "
                        "signature. Maintenance log records leaves "
                        "removed from the rain gauge funnel on 2 April. "
                        "A highly localized shower cannot be ruled out."
                    )

    # 2. S02: Pressure shift after board replacement
    s02 = station_data.get("S02")

    if s02 is not None:
        previous_time = pd.Timestamp("2025-03-21T17:10:00Z")
        current_time = pd.Timestamp("2025-03-21T17:20:00Z")

        previous = s02[
            s02["timestamp_utc"] == previous_time
        ]

        current = s02[
            s02["timestamp_utc"] == current_time
        ]

        if not previous.empty and not current.empty:
            before = previous["pressure_hpa"].iloc[0]
            after = current["pressure_hpa"].iloc[0]

            change = after - before

            if pd.notna(change) and abs(change) >= 5:
                add_flag(
                    flags,
                    "S02",
                    "pressure_hpa",
                    current_time.isoformat(),
                    current_time.isoformat(),
                    "Pressure level shift after board replacement",
                    "keep",
                    f"Pressure changed by {change:.1f} hPa "
                    "in 10 minutes. The maintenance log records "
                    "a pressure board replacement on 21 March "
                    "without calibration. Do not apply an assumed "
                    "correction without calibration evidence."
                )

    # 3. S07: Wind readings after anemometer cup replacement
    s07 = station_data.get("S07")

    if s07 is not None:
        timestamps = s07["timestamp_utc"]

        before_start = pd.Timestamp("2025-03-01T00:00:00Z")
        before_end = pd.Timestamp("2025-03-26T23:50:00Z")
        after_start = pd.Timestamp("2025-03-27T00:00:00Z")

        before_data = s07[
            (timestamps >= before_start) &
            (timestamps <= before_end)
        ]

        after_data = s07[timestamps >= after_start]

        before_mean = before_data["wind_kmh"].mean()
        after_mean = after_data["wind_kmh"].mean()

        if (
            pd.notna(before_mean)
            and pd.notna(after_mean)
            and before_mean > 0
            and after_mean < before_mean * 0.5
        ):
            add_flag(
                flags,
                "S07",
                "wind_kmh",
                after_start.isoformat(),
                s07["timestamp_utc"].max().isoformat(),
                "Wind level changed after anemometer replacement",
                "keep",
                f"Mean wind speed was {before_mean:.2f} km/h "
                f"before the replacement period and "
                f"{after_mean:.2f} km/h afterwards. "
                "The maintenance log records replacement of "
                "cracked anemometer cups with a different brand "
                "on 26 March. A calibration factor cannot be "
                "assumed, so retain the readings with a warning."
            )

    # 4. S05: GPS latitude mismatch against station reference
    gps_folder = data_folder / "gps"
    stations_file = data_folder / "stations.csv"

    gps_file = gps_folder / "S05.nmea"

    if gps_file.exists() and stations_file.exists():

        stations = pd.read_csv(stations_file)

        reference = stations[
            stations["station_id"] == "S05"
        ]

        gps_latitudes = []

        def nmea_to_decimal(value, direction):
            if not value:
                return None

            degrees = int(float(value) // 100)
            minutes = float(value) - degrees * 100

            decimal = degrees + minutes / 60

            if direction in ("S", "W"):
                decimal = -decimal

            return decimal

        with open(gps_file, "r", encoding="utf-8") as file:

            for line in file:
                parts = line.strip().split(",")

                if len(parts) < 8:
                    continue

                if parts[1] != "$GPRMC":
                    continue

                if parts[3] != "A":
                    continue

                try:
                    latitude = nmea_to_decimal(
                        parts[4],
                        parts[5]
                    )

                    if latitude is not None:
                        gps_latitudes.append(latitude)

                except (ValueError, IndexError):
                    continue

        if not reference.empty and gps_latitudes:

            reference_latitude = float(
                reference["lat"].iloc[0]
            )

            median_gps_latitude = float(
                pd.Series(gps_latitudes).median()
            )

            difference = abs(
                median_gps_latitude - reference_latitude
            )

            # Approximately 1 degree latitude = 111 km
            distance_km = difference * 111

            if distance_km > 1:
                add_flag(
                    flags,
                    "S05",
                    "gps_latitude",
                    "2025-03-01",
                    "2025-04-11",
                    "GPS latitude differs from station reference",
                    "keep",
                    f"Median valid GPS latitude: "
                    f"{median_gps_latitude:.6f}. "
                    f"Station reference latitude: "
                    f"{reference_latitude:.6f}. "
                    f"Approximate north-south difference: "
                    f"{distance_km:.2f} km. Verify station metadata "
                    "or GPS configuration. Do not exclude weather "
                    "measurements solely because of this mismatch."
                )

    print("Investigation-based findings completed.")


def main():
    """Run all checks and generate flags.csv."""

    if len(sys.argv) != 2:
        print("Usage: python checker.py <data_pack_folder>")
        sys.exit(1)

    data_folder = Path(sys.argv[1])

    if not data_folder.is_dir():
        print(f"Error: Data folder not found: {data_folder}")
        sys.exit(1)

    print("Weather Station Data Quality Checker")
    print("-------------------------------------")
    print(f"Data folder: {data_folder}")
    print("\nLoading station data...")

    flags = []

    station_data = load_station_data(data_folder)

    print("\nData loading completed!")
    print(f"Successfully loaded {len(station_data)} stations.")

    # Run all quality checks
    check_invalid_timestamps(station_data, flags)
    check_duplicate_timestamps(station_data, flags)
    check_duplicate_rows(station_data, flags)
    check_missing_observations(station_data, flags)
    check_physical_limits(station_data, flags)
    check_timestamp_order(station_data, flags)
    add_investigation_flags(data_folder, station_data, flags)

    # Generate the output CSV
    flags_df = pd.DataFrame(
        flags,
        columns=FLAG_COLUMNS
    )

    output_file = Path.cwd() / "flags.csv"

    flags_df.to_csv(
        output_file,
        index=False
    )

    print("\nAll quality checks completed.")
    print(f"Total flags detected: {len(flags_df)}")
    print(f"Flags saved successfully: {output_file}")


if __name__ == "__main__":
    main()
