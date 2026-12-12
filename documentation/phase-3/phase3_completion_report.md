# Phase 3 Completion Report & Viva Preparation Guide

**Project:** Formula 1 Performance Analytics: Driver, Constructor and Race Strategy Analysis  
**Database:** `f1_analytics_2015_2026` (`127.0.0.1:27017`, MongoDB `8.0.4`)  
**Status:** **COMPLETE**

---

## 1. Phase 3 Completion Checklist

- [x] **Step 1 — Pre-analysis verification:** Verified `f1_analytics_2015_2026` (`27,848` docs across 9 collections, all 17 user indexes intact).
- [x] **Step 2 — Analytical design:** Defined metrics, null/status rules, and historical caveats for all 4 business problems.
- [x] **Steps 3–6 — Execute BP1–BP4:** Executed **16** MongoDB aggregation pipelines directly on `f1_analytics_2015_2026` and exported verified JSON outputs.
- [x] **Visualisations:** Generated **6** charts in `project/documentation/phase-3/charts/` linked to documented query IDs.
- [x] **Step 7 — Consolidation:** Documented cross-problem insights, recommendations, and limitations.
- [x] **Step 8 — Viva preparation:** Prepared beginner-friendly explanations and Viva Q&A below.
- [x] **Step 9 — Safeguards:** Zero raw/processed file modifications, zero database/index alterations, zero Git operations.

**Incomplete Work:** None. *(MongoDB Compass GUI screenshots are not auto-captured; all outputs are reproducible in Compass using the pipelines in `mongodb_aggregation_query_library.md`.)*

---

## 2. Deliverable Locations

- `project/documentation/phase-3/phase3_execution_report.md`
- `project/documentation/phase-3/business_problem_1_driver_analysis.md`
- `project/documentation/phase-3/business_problem_2_constructor_analysis.md`
- `project/documentation/phase-3/business_problem_3_qualifying_race_analysis.md`
- `project/documentation/phase-3/business_problem_4_pit_stop_analysis.md`
- `project/documentation/phase-3/mongodb_aggregation_query_library.md`
- `project/documentation/phase-3/business_insights_and_recommendations.md`
- `project/documentation/phase-3/data_limitations_and_analytical_caveats.md`
- `project/documentation/phase-3/phase3_completion_report.md`
- `project/documentation/phase-3/outputs/*.json` (16 query exports + summary)
- `project/documentation/phase-3/charts/*.png` (6 charts)

---

## 3. Academic Viva Questions & Concise Answers

1. **Why was F1DB selected?**  
   F1DB (`v2026.23.0`, CC BY 4.0) is an open-source, structured, up-to-date Formula 1 database covering 1950–2026 with consistent relational IDs across races, drivers, constructors, qualifying, and pit stops.
2. **Why was the `2015–2026` period chosen?**  
   2015 marks Max Verstappen's Formula 1 debut and provides a modern, hybrid-era 12-season window (`256` races) rather than mixing 1950s–1980s rules and sparse records.
3. **Why design 9 referenced collections instead of embedding everything into `drivers` or `races`?**  
   Active drivers have 200+ race results and 400+ pit stops; embedding them would bloat documents, duplicate constructor/circuit metadata, and complicate cross-team aggregations. Referencing lets each CSV import 1-to-1 into Compass and join cleanly via `$lookup`.
4. **What is the difference between a single-field `$lookup` and a compound two-field `$lookup`?**  
   Single-field `$lookup` (`localField`/`foreignField`) joins on one key (e.g., `driverId` → `drivers.id`). A compound join (`race_results` ↔ `qualifying_results`) must match **both** `raceId` and `driverId`, so it uses `let` + `pipeline` + `$expr` + `$and`.
5. **Why create unique and compound indexes?**  
   Unique indexes (`{ raceId: 1, driverId: 1 }`, `{ raceId: 1, driverId: 1, stop: 1 }`) enforce data integrity (no duplicate entries), while `{ year: 1, driverId: 1 }` speeds up `$match` and `$group` aggregations.
6. **How did you handle missing values (`null`)?**  
   Structural nulls (`positionNumber: null` for DNF/DNS/DSQ/NC, `points: null` for 0-point finishes, `q2Millis`/`q3Millis: null` for Q1/Q2 eliminations) are preserved as BSON `null`. Only inside point-sum queries do we use `$ifNull: ["$points", 0]`, and `null` positions are excluded from averages.
7. **Why retain pit-stop times above 60 seconds, and why use the median?**  
   `pit_stops.timeMillis` measures total pit-lane elapsed time (entry to exit), which includes red-flag wait times (up to `3,069,017 ms` in 2022 British GP). Deleting them would falsify historical records; keeping them and using `timeMillis <= 60000` with **median** prevents 4x–6x mean distortion.
8. **What is the difference between `qualificationPositionNumber` and `gridPositionNumber`?**  
   `qualificationPositionNumber` is Saturday qualifying rank; `gridPositionNumber` is Sunday's actual starting slot after grid penalties or pit-lane starts.
9. **What is the difference between `race_results.points` and `driver_standings.points`?**  
   `race_results.points` records points earned in that single Grand Prix; `driver_standings.points` is the cumulative season total (which also includes Sprint race points from 2021+).
10. **What is the difference between a finding, an inference/interpretation, and a recommendation?**  
    A **finding** is a verified number from MongoDB (e.g., P1 win rate is `55.3%`); an **interpretation** explains what it means in F1 operations; a **recommendation** is an actionable step conditioned on the data and its limitations.
