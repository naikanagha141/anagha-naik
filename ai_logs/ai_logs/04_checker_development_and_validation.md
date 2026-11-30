# 04 – Checker Development and Validation

## Main deliverable
A command-line checker was developed in the repository root as `checker.py`. It accepts one data-pack folder argument and writes `flags.csv` into the current working directory.

Run command:

```powershell
python checker.py "<data_pack_folder>"
```

Example:

```powershell
python checker.py "C:\Users\naika\OneDrive\Documents\Aeron zip extracted"
```

## General checks implemented
- Invalid and missing timestamps.
- Conflicting duplicate timestamps.
- Completely duplicated weather observations.
- Missing expected observations and time gaps.
- Broad physical sensor-limit violations.
- Backwards timestamp sequences.

## Evidence-based investigation flags
Additional flags captured the supplied-pack findings for:
- S02 pressure shift after board replacement.
- S04 suspicious isolated rainfall readings.
- S05 GPS latitude mismatch.
- S07 wind-level change after anemometer replacement.

These investigation rules are specific to the evidence in the supplied assignment pack. The general validation checks are intended to work on other packs with the same file format.

## Duplicate handling refinement
An early checker result counted exact duplicate timestamps both as duplicate timestamps and as completely duplicated observations. The duplicate-timestamp logic was refined to suppress the redundant timestamp flag when all weather fields at that timestamp were identical. This reduced the baseline result from 780 to 636 flags before the investigation-based findings were added.

## Final verified run
The final run loaded all eight stations and reported:
- 36 conflicting duplicate timestamp flags at S06.
- 144 exact duplicate groups at S08.
- 214 missing expected observations at S08.
- Two S03 temperature readings outside broad physical limits.
- 451 S05 humidity readings outside broad physical limits.
- One backwards timestamp transition at S06 and one at S08.

After adding the investigation-based findings, the final output contained **642 flags**.

The final CSV columns were verified as:
`station_id`, `channel`, `start_utc`, `end_utc`, `issue`, `action`, `note`.

Actions used were `exclude` and `keep`; no unsupported automatic correction was applied.
