# Dataset Source & Reproducibility

- **Dataset:** F1DB — Formula 1 Database
- **Official Repository:** https://github.com/f1db/f1db
- **Official Releases:** https://github.com/f1db/f1db/releases
- **Release Used:** `v2026.23.0` (covering 1950 through Round 23 of the 2026 season, Abu Dhabi GP on `2026-12-06`)
- **Format Used:** `f1db-csv` (47 CSV files)
- **Analytical Subset:** `2015–2026` inclusive (9 core collections, `27,848` total documents)

## Why Raw CSVs Are Excluded from Git
Per repository hygiene and data-size guidelines, the 47 raw F1DB CSVs and original ZIP archive are not committed to Git. Any group member can reproduce the exact filtered dataset by downloading `v2026.23.0` (`f1db-csv.zip`) from the official release page into `project/data/raw/f1db-csv/` and running `scripts/phase1_filter_and_audit.py`.
