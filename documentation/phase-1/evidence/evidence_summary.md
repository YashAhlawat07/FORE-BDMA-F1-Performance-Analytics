# Deliverable 7: Phase 1 Supporting Evidence Summary

All Phase 1 findings are backed by verifiable local artefacts and machine-generated validation outputs. No fake screenshots or unverified claims are included.

---

## 1. Local Folder Structure Created / Verified

- `project/data/raw/f1db-csv/` — Original 47 F1DB `v2026.23.0` CSV files (**untouched, read-only**).
- `project/data/processed/2015-2026/` — 9 filtered working CSV files for 2015–2026.
- `project/scripts/phase1_filter_and_audit.py` — Reproducible Python 3.12 script used to filter and validate all counts, keys, foreign keys, missingness, and pit-stop distributions.
- `project/documentation/phase-1/data-audit/dataset_inventory.md` — 47-file inventory & core selection.
- `project/documentation/phase-1/data-audit/filtering_report.md` — Original vs. filtered counts & year coverage.
- `project/documentation/phase-1/data-audit/data_quality_report.md` — Missingness, duplicates, keys, FKs, unusual values, pit-stop deep dive, historical limitations.
- `project/documentation/phase-1/data-dictionary/data_dictionary.md` — Complete field-level documentation for all 9 collections.
- `project/documentation/phase-1/mongodb-design/mongodb_design.md` — Proposed 9-collection MongoDB Compass schema & `$lookup` design.
- `project/documentation/phase-1/business_problem_suitability.md` — Suitability assessment for all 4 business problems.
- `project/documentation/phase-1/evidence/audit_metrics.json` — Complete machine-readable audit output (missing counts, key uniqueness checks, 22 FK checks, pit-stop percentiles/extremes, unusual values).
- `project/documentation/phase-1/phase1_completion_report.md` — Final Phase 1 completion report.

---

## 2. Verified Summary Metrics (From `audit_metrics.json`)

- **Source CSVs:** 47 files verified; latest race `id=1172` (`2026-12-06`, Abu Dhabi GP 2026), confirming `v2026.23.0`.
- **Filtered Counts (2015–2026):** `races` = 256, `race_results` = 5,207, `qualifying_results` = 5,190, `pit_stops` = 9,117, `driver_standings` = 5,364, `constructor_standings` = 2,599, `drivers` = 59, `constructors` = 23, `circuits` = 33.
- **Exact Row Duplicates:** 0 across all 9 collections.
- **Candidate Keys:** 100% unique with 0 null keys across all 9 collections.
- **Foreign-Key Validation:** 22/22 relationships passed with **0 orphan references** and **0 null FKs**.
- **Pit-Stop Distribution:** 9,117 rows, 0 nulls, min `12,804 ms`, median `23,946 ms`, mean `101,960.38 ms`, max `3,069,017 ms` (2022 British GP Lap 1 red flag).
