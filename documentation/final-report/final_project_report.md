# Formula 1 Performance Analytics
## Final Project Report — Group 8

**Institution:** FORE School of Management, New Delhi  
**Programme:** PGDM — Big Data Analytics  
**Course:** Big Data Management & Analytics  
**Project:** Formula 1 Performance Analytics: Driver, Constructor, Circuit and Race Strategy Analysis  
**Database:** `f1_analytics_2015_2026`  
**Technology:** MongoDB Community Server 8.0.4 and MongoDB Compass  
**Dataset:** F1DB `v2026.23.0`, analytical period 2015–2026 inclusive

---

## 1. Group details

| Name | Roll number |
|---|---:|
| Yash Ahlawat | 075054 |
| Bhanu Priya | 065019 |
| Saahil Srivastava | 075038 |
| Shreya Khandelwal | 075044 |
| Arpit Ganotra | 075012 |

The project team has confirmed that its five-member composition was approved. The team's project workstreams are recorded in [team_members_and_responsibilities.md](../../requirements/team_members_and_responsibilities.md).

## 2. Executive summary

This project applies MongoDB data modelling and aggregation to Formula 1 race data to examine driver consistency, constructor competitiveness, qualifying-to-race conversion, pit-stop operational efficiency and circuit characteristics. The analysis covers **256 Grands Prix from 2015 through 2026**, using **27,848 documents across nine collections**.

The results show why performance should not be judged using a single headline metric. Lewis Hamilton led the analysed drivers in cumulative Grand Prix points and top-10 consistency, while Max Verstappen led in wins. Mercedes led the pooled constructor points and scoring-entry comparisons. Starting from P1 or P2 was strongly associated with winning. Pit-lane time comparisons required robust statistics because exceptional long stops distorted means. Circuit-type podium and points-scoring rates were similar in the pooled sample, while observed DNF rates differed modestly.

The analysis is descriptive and supports historical benchmarking and further investigation; it does not establish causal effects or independently determine team strategy.

## 3. Business context and project objectives

Formula 1 teams manage performance across drivers, constructors, qualifying sessions, race execution, pit-lane operations and circuits. Historical event data can support benchmarking, reveal patterns and help teams identify where more detailed operational investigation may be useful.

**Central business problem:** How can Formula 1 teams use historical race, driver, constructor, qualifying, pit-stop and circuit-profile data to evaluate performance, identify operational weaknesses and improve future race preparation?

**Objectives**
1. Verify the dataset source, scope, licence, structure and data quality.
2. Prepare a consistent 2015–2026 analytical subset.
3. Design, implement and validate a referenced MongoDB database.
4. Execute aggregation pipelines for five distinct business problems.
5. Reconcile outputs, visualise findings and communicate recommendations and limitations.

## 4. Dataset source and scope

**Source:** F1DB — Formula 1 Database, release `v2026.23.0`, maintained by Marcel Overdijk and contributors.  
**Licence:** Creative Commons Attribution 4.0 International (CC BY 4.0).  
**Source coverage:** 1950 through the 2026 season.  
**Analytical scope:** 2015–2026 inclusive.

The nine processed CSV collections contain:

| Collection | Documents |
|---|---:|
| drivers | 59 |
| constructors | 23 |
| circuits | 33 |
| races | 256 |
| race_results | 5,207 |
| qualifying_results | 5,190 |
| pit_stops | 9,117 |
| driver_standings | 5,364 |
| constructor_standings | 2,599 |
| **Total** | **27,848** |

The raw release is not committed to the repository. The processed CSVs, source release details and reproducibility instructions are committed. See [dataset source](../../references/dataset_source.md) and [licence attribution](../../references/attribution_and_licence.md).

## 5. Data quality and preparation

The project inventory and audit cover source scope, record meaning, data types, null semantics, candidate keys, duplicate checks, foreign-key relationships, plausible values and analytical fitness.

Key safeguards include:
- The original raw source files were preserved; the analytical subset is stored separately.
- The nine processed collections contain 27,848 records.
- The data-quality audit recorded zero exact duplicates in the checked dataset and validated candidate keys and reference relationships.
- MongoDB relationship validation documented zero orphan records across the tested joins.
- Structural nulls were preserved rather than silently converted to zero. Non-finish statuses such as DNF, DNS, DNP, DSQ and NC were treated distinctly where required.
- All 9,117 pit-stop records were retained. Stops exceeding 60 seconds were separated for sensitivity analysis rather than deleted.
- All-time driver and constructor reference totals were not used as 2015–2026 performance metrics.

The detailed evidence is in [data quality report](../phase-1/data-audit/data_quality_report.md), [data dictionary](../phase-1/data-dictionary/data_dictionary.md), [filtering report](../phase-1/data-audit/filtering_report.md) and [Phase 1 completion report](../phase-1/phase1_completion_report.md).

## 6. MongoDB database design and implementation

The project uses a **referenced nine-collection model** in database `f1_analytics_2015_2026`. Event-level collections reference drivers, constructors, circuits and races using stable identifiers. This structure supports aggregation and relationship analysis through MongoDB `$lookup`.

The implementation report records:
- 27,848 imported documents across nine collections.
- Explicit BSON typing and preservation of structural null values.
- 10 unique indexes and seven supporting indexes.
- Validation of document counts, index presence and foreign-key relationships.
- Compound joins where the relationship requires both `raceId` and `driverId`.

See [MongoDB design](../../database/database_design/mongodb_design.md), [database implementation](../phase-2/database_implementation_report.md), [indexing report](../../database/indexes/indexing_report.md), [relationship validation](../../database/relationships/relationship_validation_report.md) and [Compass instructions](../phase-2/mongodb_compass_steps.md).

## 7. Business problem analyses

### BP1 — Driver performance and consistency

**Business question:** Can a driver's performance be evaluated using only race wins and championship points, or should consistency and reliability also be considered?

The analysis compares Grand Prix points, wins, podiums, points per start, top-10 finish rate, classified finishes and DNF indicators.

**Key findings:** Lewis Hamilton recorded 3,725.5 Grand Prix points and a 92.2% top-10 finish rate. Max Verstappen recorded the highest win count in the period (76) and 141 podiums. The comparison illustrates why wins, cumulative points and reliability should be considered together.

**Recommendation:** Benchmark drivers using a balanced set of output and reliability indicators, while recognising that car competitiveness and mechanical reliability influence race outcomes.

Detailed report: [BP1 driver analysis](../phase-3/business_problem_1_driver_analysis.md).

### BP2 — Constructor competitiveness

**Business question:** Does having the highest number of race wins necessarily make a constructor the most competitive team?

The analysis compares Grand Prix points, wins, podiums, points per race, points-scoring entry frequency, season trends and driver contributions.

**Key findings:** Mercedes recorded 7,104.5 Grand Prix points and an 88.5% points-scoring entry rate. Ferrari's points-scoring entry rate was 81.4%, compared with Red Bull's 78.3%, despite Red Bull recording more wins than Ferrari.

**Recommendation:** Evaluate constructor competitiveness through points productivity, consistency and contribution from both cars rather than wins alone.

Detailed report: [BP2 constructor analysis](../phase-3/business_problem_2_constructor_analysis.md).

### BP3 — Qualifying-to-race conversion

**Business question:** Does securing a front-row starting position significantly increase a driver's chances of winning a race?

The analysis compares actual starting-grid slots with classified finishes, win and podium conversion, and net grid-to-finish movement.

**Key findings:** P1 starters won 55.3% of the races in which they started from pole and achieved an 82.0% podium rate. P1 and P2 starters together won 201 of 256 races (78.5%).

**Recommendation:** Treat qualifying position as a major performance benchmark and assess race execution relative to the driver's starting slot. Net position movement should not be interpreted as a direct count of overtakes.

Detailed report: [BP3 qualifying-to-race analysis](../phase-3/business_problem_3_qualifying_race_analysis.md).

### BP4 — Pit-stop operational efficiency

**Business question:** Can a constructor's pit-stop efficiency be judged simply by its average pit-stop time?

The analysis compares pit-lane elapsed time using medians, means, standard deviation, season trends and within-team driver comparisons.

**Key findings:** Of 9,117 recorded stops, 514 (5.64%) exceeded 60 seconds. These exceptional durations strongly inflate means. The primary comparison therefore uses stops of 60 seconds or less and median time, while retaining all observations for sensitivity analysis.

**Recommendation:** Use median and dispersion for typical pit-lane benchmarking, and investigate unusually long stops separately. The recorded field represents total pit-lane elapsed time, not stationary tyre-change duration.

Detailed report: [BP4 pit-stop analysis](../phase-3/business_problem_4_pit_stop_analysis.md).

### BP5 — Circuit characteristics and race outcomes

**Business question:** Do different types of Formula 1 circuits create different racing conditions and levels of race attrition?

The analysis compares calendar composition, podium and points-scoring rates, DNF and non-classified outcomes, grid-to-finish movement, lap-length bands and turn-count bands.

**Key findings:** Podium rates were approximately 14.9% and points-scoring rates approximately 49.6% across the RACE, STREET and ROAD categories. DNF rates of actual starts were 12.92% for RACE circuits, 16.17% for STREET circuits and 15.60% for ROAD circuits. The ROAD category contains only seven races at one venue.

**Recommendation:** Use circuit profiles as context for venue-specific historical review rather than as standalone predictors of reliability, overtaking or setup requirements.

Detailed report: [BP5 circuit analysis](../phase-4/business_problem_5_circuit_analysis.md).

## 8. Query execution, outputs and visualisations

The repository includes the BP1–BP4 aggregation query library, BP5 query library, exported JSON results and 12 chart PNGs. BP5 has five output groups: Q1, Q2, Q3, Q4A and Q4B. Execution reports describe database verification, row counts and reconciliation checks.

- [BP1–BP4 query library](../phase-3/mongodb_aggregation_query_library.md)
- [BP5 query library](../phase-4/bp5_query_library.md)
- [All exported outputs](../../outputs/)
- [All charts](../../visualisations/charts/)
- [Consolidated business insights and recommendations](../phase-3/business_insights_and_recommendations.md)

## 9. Dashboard and presentation

The project team's shared Atlas Charts dashboard URL is recorded in the [README](../../README.md). Dashboard availability and public access should be checked in a signed-out browser before the LMS submission.

The final presentation is [Group8_F1_PerformanceAnalytics.pptx](../../presentation/Group8_F1_PerformanceAnalytics.pptx). The chart PNGs and JSON exports provide a fallback if a live dashboard demonstration is unavailable.

## 10. Limitations

1. The period includes multiple technical and sporting regulation eras and varying season lengths.
2. Sprint points and Grand Prix race-result points have different scopes; the chosen metric is stated in each analysis.
3. Constructor rebrands may appear as separate identifiers; historical team continuity is not assumed without an explicit mapping.
4. Grid-to-finish movement is not a direct overtaking count.
5. Pit-lane elapsed time is not stationary tyre-change duration.
6. Circuit-type groups are uneven, especially ROAD (seven races at one venue).
7. The data does not include complete budgets, cost-cap information, tyre telemetry, weather, car setup or direct causal incident measures.
8. The findings are observational and descriptive; they do not establish causation.

## 11. Conclusion

The project demonstrates how a validated, indexed MongoDB database can support multi-collection Formula 1 analytics. The five business problems show the value of combining performance, consistency, operational and circuit-context measures rather than relying on single headline statistics. Reproducible source data, validation reports, query libraries, JSON outputs, charts and a final presentation are packaged in the repository.

## 12. References

1. F1DB — Formula 1 Database, release `v2026.23.0`, Marcel Overdijk and contributors. [GitHub repository](https://github.com/f1db/f1db). Licensed under [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/).
2. MongoDB documentation. [Aggregation pipeline](https://www.mongodb.com/docs/manual/core/aggregation-pipeline/), [$lookup](https://www.mongodb.com/docs/manual/reference/operator/aggregation/lookup/) and [indexes](https://www.mongodb.com/docs/manual/indexes/).

---

**Repository:** [FORE-BDMA-F1-Performance-Analytics](https://github.com/YashAhlawat07/FORE-BDMA-F1-Performance-Analytics)  
**Primary branch:** `main`
