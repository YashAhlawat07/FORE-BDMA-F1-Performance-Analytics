# Deliverable 8: Phase 1 Completion Report

**Project:** Formula 1 Performance Analytics: Driver, Constructor and Race Strategy Analysis  
**Phase:** PHASE 1 — Dataset Verification, Data Filtering, Data Quality Audit, Data Dictionary and MongoDB Database Design  
**Status:** **COMPLETE — Awaiting Explicit Approval for Phase 2**

---

## 1. Completed Work

All Phase 1 tasks (Tasks A–I) have been completed and verified:

1. **Source Dataset Verification (Task A):** Inspected `project/data/raw/f1db-csv/` (read-only). Verified **47** CSV files matching F1DB `v2026.23.0` (1950–2026, ending with Round 23 Abu Dhabi GP on `2026-12-06`, CC BY 4.0 licence, no 2027 alpha data).
2. **Core Collection Selection (Task B):** Evaluated and confirmed the **9 core collections** (`drivers`, `constructors`, `circuits`, `races`, `race_results`, `qualifying_results`, `pit_stops`, `driver_standings`, `constructor_standings`) are sufficient for all 4 business problems.
3. **2015–2026 Filtering (Task C):** Created 9 filtered working CSVs in `project/data/processed/2015-2026/` without modifying any original field values:
   - `races`: **256** | `race_results`: **5,207** | `qualifying_results`: **5,190** | `pit_stops`: **9,117**
   - `driver_standings`: **5,364** | `constructor_standings`: **2,599**
   - `drivers`: **59** | `constructors`: **23** | `circuits`: **33**
4. **Data Quality Audit (Task D):** Audited missingness, exact duplicates (0), candidate keys (all 9 unique with 0 nulls), 22 foreign-key relationships (0 orphans), unusual values (half-point 2021 Belgian GP, 26-point races, negative `positionsGained`, DNF/DNS/DSQ/NC codes), and historical limitations.
5. **Pit-Stop Investigation (Task E):** Verified `time`/`timeMillis` represent **pit-lane elapsed time** (not stationary tyre-change time), with median `23,946 ms` and max `3,069,017 ms` (2022 British GP red flag), and documented Phase 2 handling rules.
6. **Data Dictionary (Task F):** Documented every field across all 9 collections with observed types, examples, null percentages, key roles, units, and PGDM-friendly explanations.
7. **MongoDB Database Design (Task G):** Designed a 9-collection referenced schema for MongoDB Compass with illustrative JSON documents from actual CSV rows and `$lookup` aggregation patterns.
8. **Business Problem Suitability (Task H):** Assessed data coverage, fields, limitations, and analytical boundaries for all 4 business problems.
9. **Evidence & Reporting (Task I):** Saved `audit_metrics.json`, `evidence_summary.md`, and all Phase 1 reports.

---

## 2. Incomplete Work (Intentionally Deferred to Phase 2)

Per Phase 1 restrictions, the following Phase 2 activities have **not** been started:
- Creating the MongoDB database (`f1_analytics_2015_2026`).
- Importing the 9 filtered CSVs into MongoDB Compass.
- Creating MongoDB indexes or running analytical aggregation queries.
- Generating charts, dashboards, business insights, or recommendations.

---

## 3. Issues Discovered

1. **Pit-Stop Red-Flag Skew:** 477 pit-stop records exceed 5 minutes (max `3,069,017 ms`) due to red-flag stoppages keeping the pit-lane clock running; mean (`101.96 s`) is heavily distorted compared to median (`23.95 s`).
2. **All-Time Totals in Reference Tables:** `drivers.total*` and `constructors.total*` include pre-2015 history and must not be used for 2015–2026 metrics.
3. **Points & Season Length Changes:** Fastest-lap bonus (+1) existed only in 2019–2024; Sprint points are included in standings but not GP `race_results`; 2021 Belgian GP awarded half points; season lengths varied from 17 to 24 races.
4. **Structural Nulls:** `qualifying_results.time` is 100% null (knockout Q1/Q2/Q3 used instead); `race_results.points` is null for 0-point finishes; `race_results.positionNumber` is null for DNF/DNS/DSQ/NC.

---

## 4. Decisions Requiring Your Approval

Before proceeding to Phase 2, please confirm:
1. **Approval of the 9-collection MongoDB Compass design** (`mongodb_design.md`) and database name `f1_analytics_2015_2026`.
2. **Pit-stop outlier handling rule for Phase 2 queries:** Retain all 9,117 rows in MongoDB, and apply a query-level filter (e.g., `timeMillis <= 60000`) plus median aggregation when comparing normal racing pit-lane efficiency.
3. **Sprint race scope:** Keep Sprint races excluded from core GP collections (noting that Sprint points are already reflected in `driver_standings` and `constructor_standings`).
4. **Authorisation to begin Phase 2:** Permission to import the 9 filtered CSVs into MongoDB Compass, create indexes, and execute analytical queries.

---

## 5. Acceptance Criteria Checklist

- [x] Original F1DB dataset verified (`v2026.23.0`, 47 CSVs, CC BY 4.0, untouched).
- [x] All 47 source CSVs inventoried.
- [x] Nine proposed core datasets evaluated.
- [x] Analytical datasets filtered to `2015–2026` and reference collections filtered via ID unions.
- [x] Original and filtered row counts documented and matched.
- [x] Missing values, duplicate patterns, candidate keys, and 22 foreign-key relationships audited.
- [x] Unusual records and pit-stop meanings/limitations investigated and documented.
- [x] Complete data dictionary, MongoDB design, suitability assessment, evidence, and Phase 1 report prepared.
