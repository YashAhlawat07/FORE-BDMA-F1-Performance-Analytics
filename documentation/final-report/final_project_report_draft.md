# Final Project Report (Draft for Group Review)

> **Status:** Draft for group review. BP1–BP5 analyses and repository evidence packaging (execution scripts, JSON exports and chart files) are complete in the current Git branch. Do not treat as final or submitted until group review is finished.

---

## 1. Cover Page
- **Title:** Formula 1 Performance Analytics: Driver, Constructor, Circuit and Race Strategy Analysis
- **Institution:** FORE School of Management, New Delhi
- **Programme:** PGDM – Big Data Analytics (Big Data Management & Analytics)
- **Technology:** MongoDB Community Server 8.0.4 & MongoDB Compass
- **Dataset:** F1DB `v2026.23.0` (`2015–2026` inclusive, CC BY 4.0)

## 2. Group Member Details
- Yash Ahlawat (`075054`) · Bhanu Priya (`065019`) · Saahil Srivastava (`075038`) · Shreya Khandelwal (`075044`) · Arpit Ganotra (`075012`)

## 3. Executive Summary
Using 256 Formula 1 Grands Prix (`2015–2026`, `27,848` MongoDB documents across 9 collections), this project evaluates driver consistency, constructor competitiveness, qualifying-to-race conversion, pit-stop operational efficiency and circuit characteristics. Key findings include Hamilton's `3,725.5` Grand Prix points, Mercedes' `88.5%` points-scoring entry rate, P1/P2 starters winning `201 of 256` races (`78.5%`), and the need to use median pit-lane elapsed time because exceptional long stops distort means. BP5 found similar podium (~`14.9%`) and points-scoring (~`49.6%`) rates across circuit types, while observed DNF rates ranged from `12.92%` to `16.17%` of actual starts; these pooled differences are descriptive, not causal.

## 4. Introduction & 5. Business Context
Formula 1 teams generate structured race, qualifying, pit-stop, and championship data across every Grand Prix weekend. Translating these multi-table records into actionable team-management insights requires a clean relational-to-document model in MongoDB.

## 6. Problem Statement & 7. Project Objectives
**Central Problem:** How can F1 teams use historical race, driver, constructor, qualifying, pit-stop and circuit-profile data (`2015–2026`) to evaluate performance, identify operational weaknesses and improve future race preparation?  
**Objectives:** (1) Audit & filter F1DB `2015–2026`; (2) Build & index `f1_analytics_2015_2026` in MongoDB; (3) Execute aggregation pipelines & visualisations for BP1–BP5.

## 8. Dataset Source & Description & 9. Analytical Scope
- **Source:** F1DB `v2026.23.0` (47 CSVs, 1950–2026, CC BY 4.0).
- **Scope:** `2015–2026` inclusive (`256` races), starting with Max Verstappen's 2015 debut.

## 10. Data-Quality Assessment
- 0 exact duplicates, 0 orphan foreign keys across 14 MongoDB `$lookup` relationship checks, 100% unique candidate keys.
- Structural `null`s preserved (`778` null `positionNumber` for DNF/DNS/DSQ/NC; `2,647` null `points`; `1,376` null `q2Millis`; `2,697` null `q3Millis`).
- `pit_stops.timeMillis` identified as total pit-lane elapsed time (median `23.95s`, max `3,069.017s` at 2022 British GP red flag).
- Full details: `documentation/phase-1/data-audit/data_quality_report.md`.

## 11. Data Dictionary
- Complete 9-collection field-level dictionary: `documentation/phase-1/data-dictionary/data_dictionary.md`.

## 12. MongoDB Database Design, 13. Relationships & 14. Indexing Strategy
- **9 Referenced Collections:** `drivers` (59), `constructors` (23), `circuits` (33), `races` (256), `race_results` (5,207), `qualifying_results` (5,190), `pit_stops` (9,117), `driver_standings` (5,364), `constructor_standings` (2,599).
- **Indexes:** 10 unique indexes + 7 supporting non-unique indexes (`database/indexes/indexing_report.md`).
- **Relationships:** Validated via 14 `$lookup` checks (`0` orphans) plus two-field compound `$lookup` (`raceId` + `driverId`).

## 15. MongoDB Implementation
- Database `f1_analytics_2015_2026` implemented on MongoDB 8.0.4 with verified BSON types (`int`, `double`, `bool`, `string`, `null`) and Compass inspection guide (`database/compass_instructions/mongodb_compass_steps.md`).

## 16. Five Business Problem Analyses & 17. Query Outputs
- **BP1:** `documentation/phase-3/business_problem_1_driver_analysis.md`
- **BP2:** `documentation/phase-3/business_problem_2_constructor_analysis.md`
- **BP3:** `documentation/phase-3/business_problem_3_qualifying_race_analysis.md`
- **BP4:** `documentation/phase-3/business_problem_4_pit_stop_analysis.md`
- **BP5:** [`documentation/phase-4/business_problem_5_circuit_analysis.md`](../phase-4/business_problem_5_circuit_analysis.md) (four analyses executed; BP5_Q4 split into Q4A/Q4B; script, JSON exports and six BP5 charts committed in [`scripts/phase4/`](../../scripts/phase4/), [`outputs/circuit_characteristics/`](../../outputs/circuit_characteristics/) and [`visualisations/charts/`](../../visualisations/charts/)).

## 18. Visualisations
- Six charts for BP1–BP4 and six charts for BP5 (`bp5_1` through `bp5_6`) are committed in [`visualisations/charts/`](../../visualisations/charts/) alongside their JSON source outputs in [`outputs/circuit_characteristics/`](../../outputs/circuit_characteristics/).

## 19. Business Insights & 20. Recommendations
- Consolidated in `documentation/phase-3/business_insights_and_recommendations.md`.

## 21. Limitations
- Calendar length variation (`17–24` races), `2019–2024` fastest-lap point, 2021 Belgian GP half-points, Sprint points in standings, constructor rebrandings, and pit-lane vs. stationary time (`documentation/phase-3/data_limitations_and_analytical_caveats.md`).

## 22. Conclusion
A properly indexed 9-collection MongoDB database enables reproducible, beginner-friendly `$lookup` and aggregation analytics across 12 Formula 1 seasons while preserving raw data integrity.

## 23. References & Attribution
- F1DB `v2026.23.0`: https://github.com/f1db/f1db (CC BY 4.0).

## 24. Presentation Deliverables
- Editable 8-slide PowerPoint with embedded speaker notes: `presentation/F1_Performance_Analytics_DBMS_Final_Presentation.pptx`.
- Seven-minute speaking script (420 seconds): `presentation/7_Minute_Presentation_Speaking_Script.md`.

## 25. Appendices (MongoDB Queries)
- All 16 pipelines and verified outputs: `documentation/phase-3/mongodb_aggregation_query_library.md` and `queries/`.
