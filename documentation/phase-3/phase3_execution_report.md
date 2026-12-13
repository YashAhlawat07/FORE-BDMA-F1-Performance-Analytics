# Phase 3 Execution Report

**Project:** Formula 1 Performance Analytics: Driver, Constructor and Race Strategy Analysis  
**Database:** `f1_analytics_2015_2026` (`127.0.0.1:27017`, MongoDB `8.0.4`)  
**Period:** 2015–2026 inclusive (256 Grands Prix)  
**Status:** **COMPLETE**

---

## 1. Pre-Analysis Database Verification
Before executing any queries, MongoDB was verified via `mongosh`:
- Connection `ping`: `ok: 1`
- All **9** collections verified at exact Phase 2 counts (**27,848** total documents):
  - `drivers` (59), `constructors` (23), `circuits` (33), `races` (256), `race_results` (5,207), `qualifying_results` (5,190), `pit_stops` (9,117), `driver_standings` (5,364), `constructor_standings` (2,599).
- All **17** user-created indexes (10 unique, 7 supporting) + 9 `_id_` indexes verified intact.

---

## 2. Analytical Execution Summary
- **Business Problems Answered:** All **4** approved business problems (24 sub-questions total).
- **MongoDB Aggregation Pipelines Executed:** **16** read-only pipelines (4 per business problem) executed via [phase3_run_aggregations.py](../../scripts/phase3/phase3_run_aggregations.py).
- **Outputs Exported:** 16 individual JSON result files in the repository's [`outputs/`](../../outputs/) subfolders, grouped by business problem.
- **Visualisations Generated:** **6** charts in [`visualisations/charts/`](../../visualisations/charts/) via [phase3_generate_charts.py](../../scripts/phase3/phase3_generate_charts.py), each directly linked to a documented MongoDB query.
- **Safeguards Verified:** Original raw CSVs untouched, processed CSVs untouched, MongoDB documents/indexes unmodified, and **0** Git operations performed.
