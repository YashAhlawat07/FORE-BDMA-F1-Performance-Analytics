# Formula 1 Performance Analytics
### FORE School of Management · PGDM – Big Data Analytics (BDMA)

A MongoDB-based analysis of Formula 1 driver, constructor, qualifying, pit-stop and circuit performance from **2015 to 2026**.

[![Dataset: F1DB](https://img.shields.io/badge/Dataset-F1DB_v2026.23.0-blue)](https://github.com/f1db/f1db)
[![Database: MongoDB](https://img.shields.io/badge/Database-MongoDB_8.0.4-green)](https://www.mongodb.com/)
[![Period: 2015–2026](https://img.shields.io/badge/Period-2015%E2%80%932026-lightgrey)](#dataset-and-scope)

---

## Project at a glance

| | |
|---|---|
| **Programme** | PGDM – Big Data Analytics, FORE School of Management, New Delhi |
| **Project** | Formula 1 Performance Analytics: Driver, Constructor, Circuit and Race Strategy Analysis |
| **Dataset** | [F1DB](https://github.com/f1db/f1db), release `v2026.23.0` |
| **Licence** | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) |
| **Period analysed** | 2015–2026 inclusive |
| **Local database** | `f1_analytics_2015_2026` |
| **Atlas database** | `F1_analytics_2015-2026` (verified copy) |
| **Tools** | MongoDB Community Server 8.0.4, MongoDB Compass, Python supporting scripts |

## Project objective

**Central business question:** How can Formula 1 teams use historical race, driver, constructor, qualifying, pit-stop and circuit data to evaluate performance, identify operational weaknesses and improve future race preparation?

The project uses MongoDB collections and aggregation pipelines to turn historical Formula 1 records into evidence-based performance comparisons and managerial recommendations.

## Five business problems

Each business problem describes a managerial challenge faced by a Formula 1 team. The analytical questions and metrics are used to investigate that challenge; they are not the business problem by themselves.

| # | Business problem and managerial challenge | Decision the analysis is intended to support |
|---|---|---|
| **BP1** | **Driver Performance and Consistency Management:** Teams need to evaluate drivers beyond headline wins and podiums. Uneven points contributions, inconsistent finishes and non-finishes can affect a team's ability to score reliably across a season. | How can teams compare drivers using points contribution, points per start, top-10 consistency and DNF indicators, while recognising the influence of car competitiveness? |
| **BP2** | **Constructor Competitiveness and Team Performance:** Teams need to understand how effectively their overall driver line-up converts race entries into points and strong results. A constructor's total performance can conceal an imbalance between its two drivers. | How can teams benchmark constructor results and assess whether points are being contributed consistently across both cars? |
| **BP3** | **Qualifying-to-Race Conversion and Race Execution:** Teams need to understand whether their qualifying performance is being converted into expected race results. A strong starting position may not translate into a similarly strong finish, while grid-to-finish movement can reveal where outcomes differ from the starting position. | How can teams evaluate race outcomes against starting-grid position and identify patterns in conversion, recovery and lost positions? |
| **BP4** | **Pit-Stop Operational Efficiency and Consistency:** Pit-stop operations are a time-sensitive part of race execution. Teams need to assess whether their pit-lane performance is consistently competitive and distinguish routine stops from unusually long events that can distort averages. | How can teams compare typical pit-lane elapsed time and variability, while separately investigating unusually long stops? |
| **BP5** | **Circuit Characteristics and Race Preparation:** Teams compete at circuits with different layouts and physical characteristics. They need to understand how historical outcomes and reliability patterns vary across circuit types, lap lengths and turn counts when preparing for different venues. | How can teams use historical circuit profiles and race outcomes to inform preparation, while avoiding unsupported assumptions that circuit characteristics alone caused an outcome? |

The project investigates these challenges using historical data from 2015–2026. The available data supports performance comparisons and descriptive associations; it does not isolate every factor affecting results or establish causation.

## Dataset and scope

The project uses the F1DB CSV release `v2026.23.0`, licensed under CC BY 4.0. The source dataset covers Formula 1 history; this project filters the analytical data to **2015–2026 inclusive**, a period beginning with Max Verstappen's Formula 1 debut season.

The project database contains **27,848 documents across nine collections**.

| Collection | Documents | Purpose |
|---|---:|---|
| `drivers` | 59 | Driver reference data |
| `constructors` | 23 | Constructor reference data |
| `circuits` | 33 | Circuit reference data |
| `races` | 256 | Grand Prix and circuit characteristics |
| `race_results` | 5,207 | Race-entry results |
| `qualifying_results` | 5,190 | Qualifying results |
| `pit_stops` | 9,117 | Pit-stop records |
| `driver_standings` | 5,364 | Driver championship snapshots |
| `constructor_standings` | 2,599 | Constructor championship snapshots |
| **Total** | **27,848** | **9 collections** |

The database uses reference collections, event records and fact/snapshot collections connected through identifiers. Unique compound indexes protect the key race-entry and pit-stop combinations; supporting indexes assist common analytical filters and joins.

A copy was transferred to MongoDB Atlas and verified against the local source: all **27,848 documents** matched by collection counts and canonical document-content hashes; all 17 user-created indexes, BSON type checks and 14 relationship checks also passed. The Atlas database is the source for the planned Atlas Charts dashboards; the local database remains the original analytical source.

## Selected findings

The following are selected results from the executed analyses. Rates and metrics use the definitions documented in the corresponding business-problem reports.

- **Driver performance:** Lewis Hamilton recorded the highest cumulative Grand Prix points total in the period (**3,725.5**); Max Verstappen recorded the most wins (**76**) and podiums (**141**).
- **Constructor performance:** Mercedes led the period in Grand Prix points (**7,104.5**) and wins (**115**).
- **Qualifying conversion:** A pole-position start converted to a win in **55.3%** of the observed cases; starting from P1 or P2 accounted for **78.5%** of all wins (201 of 256 races).
- **Pit-stop operations:** Among the large-sample constructor comparisons using stops of `timeMillis <= 60000`, Mercedes had a median pit-lane elapsed time of **23.180 seconds**.
- **Circuit characteristics:** Street-circuit entries had a higher non-classified rate (**17.32%**) than RACE-circuit entries (**14.03%**). Across turn-count bands, the DNF rate (DNFs divided by actual starts) ranged from **13.05%** on low-turn circuits to **14.68%** on high-turn circuits.

These are historical associations, not proof of causation. Net positions gained is a grid-to-finish movement measure, not a direct count of overtakes.

## MongoDB architecture and methodology

The analysis follows a consistent workflow:

1. **Source and scope:** identify the F1DB release, licence, fields and 2015–2026 filter.
2. **Data preparation:** inspect, filter, clean and validate source records while preserving the original raw files.
3. **Database implementation:** load the nine collections, apply BSON types and create unique/supporting indexes.
4. **Relationship validation:** check key uniqueness, references and joins, including compound joins where required.
5. **Business analysis:** execute MongoDB aggregation pipelines, export results and reconcile reported metrics.
6. **Interpretation:** create charts, explain findings, document limitations and derive conditional recommendations.

**Important metric definitions**

- `positionsGained = gridPositionNumber - positionNumber`; positive values indicate a better finishing position than the starting grid position.
- DNF rate is calculated as `dnfCount / actualStarts * 100`, where actual starts exclude DNS and DNP.
- `pit_stops.timeMillis` represents total pit-lane elapsed time in milliseconds; it is not only the stationary tyre-change duration.
- Null or unavailable values are not automatically converted to zero.

## Repository guide

| Folder | Contents |
|---|---|
| `requirements/` | Assignment requirements, project scope, business problems and team roles |
| `documentation/` | Data preparation, database implementation, analysis reports, limitations and viva material |
| `database/` | MongoDB design, indexes, relationships and Compass guidance |
| `queries/` | MongoDB aggregation pipelines |
| `outputs/` | Exported query results in JSON |
| `visualisations/charts/` | Charts generated from analytical outputs |
| `scripts/` | Supporting data preparation, import, validation, analysis and chart scripts |
| `presentation/` | Presentation outline and speaker notes |
| `references/` | Dataset source and licence attribution |

## Team

| Member | Roll number | Proposed area of responsibility |
|---|---:|---|
| Yash Ahlawat | `075054` | Project coordination, database design and MongoDB integration |
| Bhanu Priya | `065019` | Dataset source verification and data documentation |
| Saahil Srivastava | `075038` | Data-quality assessment and validation |
| Shreya Khandelwal | `075044` | MongoDB aggregation queries and analytical outputs |
| Arpit Ganotra | `075012` | Business interpretation, recommendations and presentation |

*Responsibilities are proposed and should be confirmed by the group.*

## Reproducing the project

To reproduce the workflow locally:

1. Download the F1DB `v2026.23.0` CSV release from the [official F1DB releases page](https://github.com/f1db/f1db/releases).
2. Place the source files in the documented raw-data directory. Keep the original files unchanged.
3. Follow the Phase 1 filtering and data-quality instructions in `documentation/`.
4. Start the local MongoDB server and follow the Phase 2 import and validation instructions.
5. Connect to `f1_analytics_2015_2026` using MongoDB Compass.
6. Run the documented aggregation pipelines and compare the results with the exported JSON outputs.
7. Use the chart-generation scripts with the verified outputs.

See the phase-specific reports and scripts for exact commands, prerequisites and file paths.

## Limitations

- The analysis period spans multiple technical and sporting regulation eras; historical comparisons need context.
- Season lengths and race formats vary. Sprint points and Grand Prix race-result points are treated according to the documented scope.
- Circuit-type samples are uneven; the ROAD category contains only seven races at one circuit and should not be generalised.
- Grid-to-finish movement is not a direct measure of overtaking.
- Pit-lane elapsed time is not equivalent to stationary tyre-change time.
- The dataset does not provide the financial and cost information needed to estimate team profitability, budgets or monetary savings.
- Observational relationships do not establish causation.

## Collaboration and responsible use

Keep `main` stable and use feature branches and pull requests for proposed changes. Do not commit raw dataset archives, local MongoDB data directories, credentials, environment files or generated caches.

AI-assisted tools were used for parts of the data-auditing, pipeline-development, documentation and charting workflow. The group is responsible for checking the outputs and being able to explain the methodology, results and limitations.

---

**Dataset attribution:** F1DB, Formula 1 Database, release `v2026.23.0`, licensed under [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/).