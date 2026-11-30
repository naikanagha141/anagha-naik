# 03 – GPS and Maintenance Investigation

## GPS parsing and coordinate comparison
The GPS files contained NMEA RMC and GGA sentences preceded by a logger timestamp. The parser therefore had to account for the extra leading field before reading NMEA sentence fields.

Valid RMC coordinates were converted from degrees-and-minutes format to decimal degrees and compared with the station reference coordinates.

Key result:
- S05 GPS latitude differed from the station reference by approximately 20.45 km.
- S05 longitude and GPS altitude were consistent with the station reference.
- The GPS latitude was close to the S04 latitude, suggesting a possible copied or misconfigured coordinate. The cause was not established.
- This metadata discrepancy was not treated as grounds to reject S05 weather measurements.

## Maintenance-event checks

### S02 – pressure board replacement
A 6.5 hPa pressure increase occurred over a 10-minute interval after the pressure board was replaced on March 21. The board was not calibrated. The pressure series was retained with a warning; no unsupported offset correction was applied.

### S04 – radiation shield and rain gauge
The temperature series around the March 15 shield incident followed broadly similar patterns to nearby stations, so no distinct temperature fault was established.

On April 2, S04 recorded three consecutive rainfall values of 11.0–11.2 mm while the other stations recorded zero over the corresponding period. Temperature, humidity and solar-radiation behaviour did not provide a clear rain signature. The same-day maintenance note recorded leaves being removed from the rain gauge funnel. The three readings were provisionally treated as likely gauge artefacts, while acknowledging that a localized shower could not be ruled out.

### S05 – humidity
The 451 humidity readings above 100% were sustained over several days and aligned with a maintenance note reporting persistent 100% humidity readings. This was the strongest candidate for a technician visit.

### S06 – logger reboot
The repeated timestamps and backwards sequence were considered in the context of the March 24 battery replacement and logger reboot. Conflicting observations were retained for review rather than arbitrarily selecting a corrected value.

### S07 – anemometer replacement
Wind measurements became unusually low after different-brand anemometer cups were installed on March 26. The post-replacement change was substantial relative to other stations, but no calibration factor could be justified. Wind data were retained with a warning.

### S08 – data gap and duplicates
The 214-observation gap and exact duplicate groups were documented separately. Duplicate copies can be removed, but missing measurements must remain missing rather than being invented.
