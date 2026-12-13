# Dataset Source & Reproducibility

- **Dataset:** F1DB — Formula 1 Database
- **Official Repository:** https://github.com/f1db/f1db
- **Official Releases:** https://github.com/f1db/f1db/releases
- **Release Used:** `v2026.23.0` (covering 1950 through Round 23 of the 2026 season, Abu Dhabi GP on `2026-12-06`)
- **Format Used:** `f1db-csv` (47 CSV files)
- **Analytical Subset:** `2015–2026` inclusive (9 core collections, `27,848` total documents)
- **Licence:** Creative Commons Attribution 4.0 International (**CC BY 4.0**) — see [Attribution and Licence](./attribution_and_licence.md)

## Committed Processed Dataset (`data/processed/2015-2026/`)
The nine processed F1DB `v2026.23.0` CSV collections covering the `2015–2026` analytical window are committed under [`data/processed/2015-2026/`](../data/processed/2015-2026/):

| Collection | Processed CSV | Records |
|---|---|---:|
| `drivers` | [`f1db-drivers.csv`](../data/processed/2015-2026/f1db-drivers.csv) | 59 |
| `constructors` | [`f1db-constructors.csv`](../data/processed/2015-2026/f1db-constructors.csv) | 23 |
| `circuits` | [`f1db-circuits.csv`](../data/processed/2015-2026/f1db-circuits.csv) | 33 |
| `races` | [`f1db-races.csv`](../data/processed/2015-2026/f1db-races.csv) | 256 |
| `race_results` | [`f1db-races-race-results.csv`](../data/processed/2015-2026/f1db-races-race-results.csv) | 5,207 |
| `qualifying_results` | [`f1db-races-qualifying-results.csv`](../data/processed/2015-2026/f1db-races-qualifying-results.csv) | 5,190 |
| `pit_stops` | [`f1db-races-pit-stops.csv`](../data/processed/2015-2026/f1db-races-pit-stops.csv) | 9,117 |
| `driver_standings` | [`f1db-races-driver-standings.csv`](../data/processed/2015-2026/f1db-races-driver-standings.csv) | 5,364 |
| `constructor_standings` | [`f1db-races-constructor-standings.csv`](../data/processed/2015-2026/f1db-races-constructor-standings.csv) | 2,599 |
| **Total** | **9 CSV files** | **27,848** |

## Why Raw CSVs Are Excluded from Git
Per repository hygiene and data-size guidelines, the 47 raw F1DB CSVs and original ZIP archive are not committed to Git. Any group member can reproduce the exact filtered dataset by downloading `v2026.23.0` (`f1db-csv.zip`) from the official release page into `data/raw/f1db-csv/` and running [`scripts/phase1_filter_and_audit.py`](../scripts/phase1_filter_and_audit.py).
