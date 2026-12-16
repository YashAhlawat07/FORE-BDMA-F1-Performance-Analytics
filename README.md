# Formula 1 Performance Analytics — Group 8

**FORE School of Management | PGDM (Big Data Analytics) | Big Data Management & Analytics**  
**Project:** Formula 1 Performance Analytics: Driver, Constructor, Circuit and Race Strategy Analysis  
**Repository:** `YashAhlawat07/FORE-BDMA-F1-Performance-Analytics`  
**Primary branch:** `main`  
**Submission deck:** [Group8_F1_PerformanceAnalytics.pptx](presentation/Group8_F1_PerformanceAnalytics.pptx)

---

## Project overview

This project uses MongoDB to analyse Formula 1 race data and translate historical performance patterns into business-relevant insights for team performance assessment and race preparation.

The analysis covers **2015–2026 inclusive** and uses the F1DB `v2026.23.0` release. The prepared dataset contains **27,848 documents across nine MongoDB collections** and **256 Grands Prix**.

### Five business problems

| ID | Business problem | Main decision supported | Analysis and visual evidence |
|---|---|---|---|
| BP1 | Driver performance and consistency | Evaluate drivers using points, consistency, classified finishes and reliability—not wins alone. | [Analysis](documentation/phase-3/business_problem_1_driver_analysis.md) · [Queries](documentation/phase-3/mongodb_aggregation_query_library.md) · [Charts](visualisations/charts/) |
| BP2 | Constructor competitiveness | Compare constructor performance using points, scoring frequency and driver contribution. | [Analysis](documentation/phase-3/business_problem_2_constructor_analysis.md) · [Queries](documentation/phase-3/mongodb_aggregation_query_library.md) · [Charts](visualisations/charts/) |
| BP3 | Qualifying-to-race conversion | Assess how starting-grid position relates to race outcomes and net position movement. | [Analysis](documentation/phase-3/business_problem_3_qualifying_race_analysis.md) · [Queries](documentation/phase-3/mongodb_aggregation_query_library.md) · [Chart](visualisations/charts/bp3_grid_vs_finish_and_conversion.png) |
| BP4 | Pit-stop operational efficiency | Compare pit-lane elapsed times using robust statistics and separate exceptional long stops. | [Analysis](documentation/phase-3/business_problem_4_pit_stop_analysis.md) · [Queries](documentation/phase-3/mongodb_aggregation_query_library.md) · [Charts](visualisations/charts/) |
| BP5 | Circuit characteristics and race outcomes | Use circuit type, lap length and turn count as context when reviewing reliability and race outcomes. | [Analysis](documentation/phase-4/business_problem_5_circuit_analysis.md) · [Query library](documentation/phase-4/bp5_query_library.md) · [Outputs](outputs/circuit_characteristics/) · [Charts](visualisations/charts/) |

## Executive findings

- **Driver performance:** Lewis Hamilton recorded 3,725.5 Grand Prix points and a 92.2% top-10 finish rate in the analysed period; Max Verstappen led the win count with 76.
- **Constructor performance:** Mercedes led the pooled constructor comparison with 7,104.5 Grand Prix points and an 88.5% points-scoring entry rate.
- **Qualifying conversion:** P1 and P2 starters won 201 of 256 races (78.5%); pole position converted to a 55.3% win rate in the analysed sample.
- **Pit-stop operations:** The primary comparison uses stops of 60 seconds or less and median pit-lane elapsed time because exceptional long stops distort arithmetic means. The field is not stationary tyre-change duration.
- **Circuit analysis:** Podium and points-scoring rates were similar across circuit types in the pooled data. Street-circuit DNF rate was 16.17% of actual starts versus 12.92% for RACE circuits; these are descriptive comparisons, not causal effects.

Full definitions, denominators, query logic, reconciliations and limitations are in the individual business-problem reports and the [consolidated insights report](documentation/phase-3/business_insights_and_recommendations.md).

## Dataset and MongoDB implementation

**Source:** [F1DB](https://github.com/f1db/f1db), release `v2026.23.0), licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

The nine processed CSVs are committed in [`data/processed/2015-2026/`](data/processed/2015-2026/).

| Collection | Documents |
|---|---:|
| `drivers` | 59 |
| `constructors` | 23 |
| `circuits` | 33 |
| `races` | 256 |
| `race_results` | 5,207 |
| `qualifying_results` | 5,190 |
| `pit_stops` | 9,117 |
| `driver_standings` | 5,364 |
| `constructor_standings` | 2,599 |
| **Total** | **27,848** |

The database is named `f1_analytics_2015_2026`. The implementation uses nine referenced collections, 10 unique indexes and seven supporting indexes. Validation reports document collection counts, BSON types, null handling and relationship checks. See [MongoDB design](database/database_design/mongodb_design.md), [indexing report](database/indexes/indexing_report.md), [relationship validation](database/relationships/relationship_validation_report.md) and [Phase 2 completion report](documentation/phase-2/phase2_completion_report.md).

### Data-quality safeguards

- Original source data is retained separately from the filtered analytical subset; raw source files are not committed.
- The committed processed dataset contains nine CSVs and 27,848 records.
- Nulls and non-finish statuses are preserved and interpreted explicitly; unavailable values are not silently treated as zero.
- Relationships and join keys were validated; the reports document zero orphan records in the tested relationships.
- Pit-stop values above 60 seconds are retained in the database and analysed separately rather than deleted.
- Grid-to-finish position movement is not described as a direct count of overtakes.
- The seven-race ROAD circuit sample is treated as small and not generalised.

See [dataset source and reproducibility](references/dataset_source.md), [licence attribution](references/attribution_and_licence.md), [data-quality report](documentation/phase-1/data-audit/data_quality_report.md) and [data dictionary](documentation/phase-1/data-dictionary/data_dictionary.md).

## Dashboard and presentation

- **Atlas Charts public dashboard:** [Open the shared dashboard](https://charts.mongodb.com/charts-project-0-ogwamfp/public/dashboards/46380331-e667-4fee-ab65-678e63637768). Test access in a signed-out browser before the LMS submission and ensure the displayed charts correspond to BP1–BP5.
- **Presentation:** [Group8_F1_PerformanceAnalytics.pptx](presentation/Group8_F1_PerformanceAnalytics.pptx) — the final eight-slide presentation deck.
- **Fallback:** The committed JSON outputs, chart PNGs, query libraries and presentation are available if a live dashboard demonstration is unavailable.

The repository currently contains the presentation deck only in `presentation/`; separate speaking-script and speaker-notes Markdown files were intentionally removed.

## Repository map

| Path | Contents |
|---|---|
| `requirements/` | Project scope, business problems, methodology, official requirements and submission checklist |
| `data/processed/2015-2026/` | Nine processed F1DB CSV collections |
| `database/` | MongoDB design, indexes, relationships and Compass guidance |
| `documentation/phase-1/` | Dataset inventory, filtering, data-quality audit, dictionary and design |
| `documentation/phase-2/` | Database implementation and verification |
| `documentation/phase-3/` | BP1–BP4 analyses, query library, insights and limitations |
| `documentation/phase-4/` | BP5 analysis, execution report and query library |
| `queries/` | Exported query-result JSONs and BP5 query guidance |
| `outputs/` | Reconciled JSON outputs, including BP5 |
| `visualisations/charts/` | Twelve analytical chart PNGs |
| `scripts/` | Data preparation, import, validation, aggregation and chart-generation scripts |
| `presentation/` | Final PowerPoint deck only |
| `references/` | Dataset source and licence attribution |
| `documentation/final-report/` | Final consolidated project report |

## Team

| Member | Roll number | Project workstream |
|---|---:|---|
| Yash Ahlawat | 075054 | Project coordination, database design, MongoDB integration and overall review |
| Bhanu Priya | 065019 | Dataset source verification and data documentation |
| Saahil Srivastava | 075038 | Data-quality assessment and validation |
| Shreya Khandelwal | 075044 | MongoDB aggregation queries and analytical outputs |
| Arpit Ganotra | 075012 | Business interpretation, recommendations and presentation |

**Team-size note:** The five-member group was approved, as confirmed by the project team. The course page's general team-size wording is retained in the official-requirements reference; this project-specific approval is recorded here.

These workstreams describe the group's project organisation; they are not a substitute for individual contribution evidence or the team's ability to explain the complete project.

## Reproducing the analysis

1. Download the F1DB `v2026.23.0` CSV release from the [official releases page](https://github.com/f1db/f1db/releases).
2. Place the raw CSVs in the documented raw-data directory; do not modify the original source files.
3. Follow the Phase 1 filtering and audit instructions in [`scripts/phase1_filter_and_audit.py`](scripts/phase1_filter_and_audit.py).
4. Start MongoDB Community Server and follow the [Compass/import instructions](documentation/phase-2/mongodb_compass_steps.md).
5. Import the nine processed collections into `f1_analytics_2015_2026` and run the documented validation checks.
6. Execute the aggregation pipelines in the [BP1–BP4 query library](documentation/phase-3/mongodb_aggregation_query_library.md) and [BP5 query library](documentation/phase-4/bp5_query_library.md).
7. Compare query results with the committed JSON outputs and regenerate charts using the scripts in `scripts/phase3/` and `scripts/phase4/`.

See the [final project report](documentation/final-report/final_project_report.md) and phase completion reports for implementation details.

## Limitations

- The analysis spans multiple technical and sporting regulation eras and different season lengths.
- Sprint points and Grand Prix race-result points have different scopes.
- Constructor rebrands appear under separate dataset identifiers unless an explicit mapping is applied.
- Grid-to-finish movement is not a direct overtaking count.
- Pit-lane elapsed time is not stationary tyre-change time.
- The dataset does not contain budgets, cost-cap data, tyre telemetry, weather, setup or direct incident-causality measures.
- Circuit-type comparisons are observational; the ROAD sample contains only seven races at one venue.

## Responsible use and AI disclosure

AI-assisted tools supported parts of research planning, data-audit and query development, documentation and chart preparation. The team is responsible for validating the outputs, understanding the methodology and being able to explain the work.

Do not commit credentials, Atlas connection strings, `.env` files, local MongoDB data directories, raw archives or generated caches. See [`.gitignore`](.gitignore).

## Attribution

F1DB — Formula 1 Database, release `v2026.23.0`, by Marcel Overdijk and contributors, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See [references/attribution_and_licence.md](references/attribution_and_licence.md).
