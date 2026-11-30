# HOW TO RUN – Weather Station Data Quality Checker

## 1. Project Overview

This project analyses weather observations from eight weather stations over a six-week period as part of the Aeron Systems AI Research Engineer Intern assignment.

The main deliverable is a reusable Python data-quality checker that accepts a weather data pack as input and generates `flags.csv` containing identified data-quality issues and recommended actions.

The project also includes exploratory analysis modules, visualizations, a network health report and engineering decision documentation.

## 2. Prerequisites

Install the following before running the project:

- Python 3.10 or later
- Git
- Visual Studio Code or Cursor
- The original extracted weather station data pack

## 3. Project Structure

The project directory should contain:

```text
anagha-naik/
│
├── checker.py
├── flags.csv
├── report.html
├── DECISIONS.md
├── HOW_TO_RUN.md
├── README.md
├── requirements.txt
├── .gitignore
│
├── data_exploration/
│   ├── load_data.py
│   ├── basic_analysis.py
│   ├── timestamp_analysis.py
│   ├── sensor_quality.py
│   ├── anomaly_detection.py
│   └── visualizations.py
│
├── ai_logs/
│
└── outputs/                 (generated locally)
```

The original dataset is maintained separately and is not included in the GitHub repository.

## 4. Expected Data Pack Structure

Extract the supplied assignment data pack before running the checker.

The data pack should have the following structure:

```text
Aeron Data Pack/
│
├── data/
│   ├── S01.csv
│   ├── S02.csv
│   ├── S03.csv
│   ├── S04.csv
│   ├── S05.csv
│   ├── S06.csv
│   ├── S07.csv
│   └── S08.csv
│
├── gps/
│   ├── S01.nmea
│   ├── S02.nmea
│   ├── S03.nmea
│   ├── S04.nmea
│   ├── S05.nmea
│   ├── S06.nmea
│   ├── S07.nmea
│   └── S08.nmea
│
├── stations.csv
├── maintenance_log.md
└── README.md
```

The checker also supports station CSV files placed directly inside the supplied data folder.

## 5. Environment Setup

### Step 1 – Open the project directory

Open the project folder in VS Code or Cursor.

Open the integrated terminal and navigate to the project directory:

```powershell
cd path\to\anagha-naik
```

### Step 2 – Create a virtual environment

```powershell
python -m venv .venv
```

### Step 3 – Activate the environment

For Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### Step 4 – Install dependencies

```powershell
pip install -r requirements.txt
```

The project uses Pandas, NumPy and Matplotlib for data processing, analysis and visualization.

## 6. Run the Main Data Quality Checker

The main checker is located in the project root as `checker.py`.

### Execution command

Run the following command from the project root:

```powershell
python checker.py "<data_pack_folder>"
```

Example:

```powershell
python checker.py "C:\Users\naika\OneDrive\Documents\Aeron zip extracted"
```

Replace the example path with the location of your extracted data pack.

### Checks performed

The checker performs the following validations:

1. **Invalid and missing timestamps:** Identifies timestamps that cannot be parsed.
2. **Conflicting duplicate timestamps:** Detects repeated timestamps containing different observations.
3. **Completely duplicated observations:** Identifies identical weather records.
4. **Missing observations:** Detects missing expected observations and recording gaps using the inferred recording interval.
5. **Physical sensor limits:** Checks readings against broad physical screening limits for temperature, humidity, pressure, wind, rainfall and solar radiation.
6. **Timestamp ordering:** Identifies backwards timestamp transitions in the original record sequence.
7. **Investigation-based checks:** Checks identified issues involving S02 pressure, S04 rainfall, S05 GPS coordinates and S07 wind measurements.

### Generated output

After execution, the checker creates:

```text
flags.csv
```

The file is generated in the current working directory, which should be the project root when using the command above.

### Output columns

| Column | Description |
|---|---|
| `station_id` | Weather station identifier |
| `channel` | Affected measurement or timestamp channel |
| `start_utc` | Start time of the identified issue |
| `end_utc` | End time of the identified issue |
| `issue` | Description of the detected problem |
| `action` | Recommended action: `exclude`, `correct` or `keep` |
| `note` | Supporting evidence and explanation |

The generated flags use `exclude` for identified invalid or duplicate observations and `keep` for issues requiring retention, review or further investigation. No unsupported automatic corrections are applied.

### Expected result for the supplied dataset

The verified run generated **642 flags**.

| Station | Identified issues | Flags |
|---|---|---:|
| S02 | Pressure shift after board replacement | 1 |
| S03 | Extreme temperature readings | 2 |
| S04 | Suspicious rainfall readings | 3 |
| S05 | GPS latitude mismatch and invalid humidity readings | 452 |
| S06 | Conflicting duplicate timestamps and backwards transition | 37 |
| S07 | Wind level change after anemometer replacement | 1 |
| S08 | Exact duplicate observations, missing observations and backwards transition | 146 |
| **Total** | | **642** |

The expected count applies to the supplied assignment dataset. Different data packs may produce different results.

## 7. Run Individual Exploratory Analysis Modules

The following modules were developed to investigate the dataset before building the main checker.

Run these commands from the project root.

### 7.1 Load weather station data

```powershell
python data_exploration/load_data.py "<data_pack_folder>"
```

Loads and inspects the station CSV files.

### 7.2 Basic data quality analysis

```powershell
python -m data_exploration.basic_analysis "<data_pack_folder>"
```

Performs initial exploratory analysis, including data types, missing values, duplicate records and statistical summaries.

### 7.3 Timestamp integrity analysis

```powershell
python -m data_exploration.timestamp_analysis "<data_pack_folder>"
```

Investigates timestamp validity, duplicate timestamps, recording intervals, missing observations and large gaps.

### 7.4 Physical sensor quality analysis

```powershell
python -m data_exploration.sensor_quality "<data_pack_folder>"
```

Checks weather measurements against broad physical screening limits.

### 7.5 Statistical anomaly detection

```powershell
python -m data_exploration.anomaly_detection "<data_pack_folder>"
```

Uses IQR-based outlier detection and sudden-change detection to identify unusual sensor behaviour.

### 7.6 Weather data visualization

```powershell
python -m data_exploration.visualizations "<data_pack_folder>"
```

Generates five time-series visualizations:

- Temperature trends
- Relative humidity trends
- Atmospheric pressure trends
- Wind speed trends
- Solar radiation trends

Generated PNG files are saved in the local `outputs/` directory.

## 8. View the Final Network Health Report

The final network health report is provided as:

```text
report.html
```

To view it:

1. Open the project folder in File Explorer.
2. Double-click `report.html`.
3. The report opens in a web browser.

To print or save a PDF:

1. Press `Ctrl + P`.
2. Select A4 paper size.
3. Check the print preview.
4. Save as PDF if required.

The report summarises station health, data suitability, the technician recommendation and limitations.

## 9. Engineering Decisions

Refer to:

```text
DECISIONS.md
```

This document explains:

- Technician visit prioritisation.
- The least certain data-quality decision and supporting evidence.
- Examples of limitations in AI-assisted analysis.
- Scaling the solution to 500 stations.
- Manual estimation of solar noon at S04 on 20 March 2025.

## 10. AI Conversation Logs

The `ai_logs/` directory is intended to contain complete exports of the AI conversations used during the assignment.

Include the relevant conversation history, including earlier approaches and dead ends, as required by the assignment.

Do not include passwords, API keys or other confidential credentials.

## 11. Recording and Submission Requirements

The assignment also requires a three-minute screen and voice recording.

The recording should demonstrate:

1. The proudest data-quality flag and the evidence supporting it.
2. The least certain flag and the reasoning behind the decision.

Upload the recording as an unlisted YouTube video or an accessible Google Drive video link.

Update the video link in the first four lines of `README.md` before final submission.

The final GitHub repository should contain:

- `checker.py`
- `flags.csv`
- `report.html`
- `DECISIONS.md`
- `README.md`
- `HOW_TO_RUN.md`
- `requirements.txt`
- `data_exploration/`
- `ai_logs/` containing the required conversation exports

Complete the Aeron Systems assignment submission form with the repository and recording details as requested.

## 12. Important Notes and Limitations

- The original weather dataset must not be uploaded to the public GitHub repository.
- Run the checker from the project root to generate `flags.csv` in the correct location.
- Physical sensor limits are broad screening thresholds, not manufacturer calibration specifications.
- Statistical anomalies do not automatically indicate sensor failure.
- Missing observations are not reconstructed using invented values.
- Uncertain readings are retained with warnings where appropriate.
- Investigation-based checks reflect findings from the supplied assignment dataset.
- The generated flag count may differ when the checker is run on another data pack.

## 13. Quick Reference – Main Execution

After completing the environment setup and activating the virtual environment, the main command required to run the checker is:

```powershell
python checker.py "<data_pack_folder>"
```

The command generates `flags.csv` in the current working directory.