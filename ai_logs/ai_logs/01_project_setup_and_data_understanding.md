# 01 – Project Setup and Data Understanding

## Project context
The conversation began with analysis of the Aeron Systems AI Engineering / AI Research Engineer Intern opportunity and the weather-station data-quality assignment. The assignment required a reusable checker, a network health report, engineering decisions, a staged GitHub history, AI-use logs and a short screen-and-voice demonstration.

## Development approach
The work was organised into incremental milestones rather than uploading the entire project at once. The repository was created as `anagha-naik`; the local project was opened in both VS Code and Cursor to become familiar with both development environments.

The original weather dataset was kept outside the public repository. A Python virtual environment was created and the analysis dependencies were installed. The project used Python, Pandas, NumPy and Matplotlib.

## Dataset understanding
The supplied pack contained eight station CSV files, station metadata, GPS NMEA records and a maintenance log. Each station recorded eight weather fields at a nominal 10-minute interval:
- `timestamp_utc`
- `temp_c`
- `rh_pct`
- `pressure_hpa`
- `wind_kmh`
- `wind_dir_deg`
- `rain_mm`
- `ghi_wm2`

The station CSV files contained 6,048 rows for S01–S07 and 5,978 rows for S08.

## Initial exploration
The initial analysis inspected data types, missing values, duplicate rows and timestamps, and numerical summaries. Important early observations included:
- No missing cells in the station CSV columns.
- S06 contained repeated timestamps.
- S08 contained exact duplicate rows and repeated timestamps.
- S03 included extreme temperature readings.
- S05 included relative-humidity values above 100%.

## Development modules
The exploratory work was separated into modules:
- `load_data.py` – discover and load station files.
- `basic_analysis.py` – initial structure, missingness, duplicates and summary statistics.

The code and findings were added to the repository progressively, with README updates and Git commits at development milestones.
