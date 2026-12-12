# FORE-BDMA-F1-Performance-Analytics

**Project Title:** Formula 1 Performance Analytics: Driver, Constructor, Circuit and Race Strategy Analysis  
**Programme:** PGDM – Big Data Analytics (BDMA), FORE School of Management, New Delhi  
**Technology:** MongoDB Community Server 8.0.4 · MongoDB Compass · Python 3.12 (supporting scripts & charts)  
**Dataset:** [F1DB — Formula 1 Database](https://github.com/f1db/f1db) (`v2026.23.0`, CC BY 4.0)  
**Analytical Period:** **2015–2026 inclusive** (256 Grands Prix)

---

## 1. Group Members & Proposed Responsibilities

| Name | Roll Number | Proposed Responsibility |
|---|---|---|
| **Yash Ahlawat** | `075054` | Project coordination, database design, MongoDB integration and overall review |
| **Bhanu Priya** | `065019` | Dataset source verification, data documentation and data dictionary |
| **Saahil Srivastava** | `075038` | Data-quality assessment, cleaning methodology and validation |
| **Shreya Khandelwal** | `075044` | MongoDB aggregation queries and analytical outputs |
| **Arpit Ganotra** | `075012` | Business interpretation, recommendations and presentation |

---

## 2. Central Business Problem & Approved Sub-Problems

**Central Question:** *How can Formula 1 teams use historical race, driver, constructor, qualifying and pit-stop data (`2015–2026`) to evaluate performance, identify operational weaknesses and improve future race preparation?*

1. **BP1 — Driver Performance & Consistency Management:** Points, wins, podiums, top-10 frequency, DNF rates, `pointsPerStart`, and season trends.
2. **BP2 — Constructor Competitiveness & Team Performance:** Team points, wins, podiums, `pointsPerRace`, points-scoring entry %, era shifts, and driver contributions.
3. **BP3 — Qualifying-to-Race Conversion & Race Execution:** Two-field `$lookup` (`raceId` + `driverId`) comparing qualifying, grid slot, and race finish (`positionsGained`).
4. **BP4 — Pit-Stop Operational Efficiency & Consistency:** Primary comparison on `timeMillis <= 60000` using **median** pit-lane elapsed time + all-record sensitivity comparison (`9,117` stops retained).
5. **BP5 — Circuit Characteristics & Race Outcomes:** Compare circuit type, course length and turn count with driver race outcomes, non-classified entries and grid-to-finish position changes (a proxy, not a direct overtaking count).

---

## 3. MongoDB Database Architecture (`f1_analytics_2015_2026`)

| Collection | Documents | Role | Primary / Unique Key |
|---|---:|---|---|
| `drivers` | 59 | Reference | `id` |
| `constructors` | 23 | Reference | `id` |
| `circuits` | 33 | Reference | `id` |
| `races` | 256 | Event Master | `id` (and `year`, `round`) |
| `race_results` | 5,207 | Fact | `(raceId, driverId)` |
| `qualifying_results` | 5,190 | Fact | `(raceId, driverId)` |
| `pit_stops` | 9,117 | Fact | `(raceId, driverId, stop)` |
| `driver_standings` | 5,364 | Snapshot | `(raceId, driverId)` |
| `constructor_standings` | 2,599 | Snapshot | `(raceId, constructorId)` |
| **TOTAL** | **27,848** | **9 Collections** | **10 unique + 7 supporting indexes; 0 orphans** |

---

## 4. Key Verified Findings (2015–2026)

- **BP1:** Lewis Hamilton leads in cumulative GP points (**3,725.5** pts, **92.2%** top-10 rate, **4.7%** DNF rate); Max Verstappen leads in wins (**76**), podiums (**141**), and average classified finish (**3.62**, **3,622.5** pts).
- **BP2:** Mercedes leads overall (**7,104.5** GP pts, **115** wins, **88.5%** scoring entries), ahead of Red Bull (**5,682.5** pts, **85** wins) and Ferrari (**5,197.5** pts, **81.4%** scoring entries).
- **BP3:** Starting **P1** yields a **55.3%** win rate and **82.0%** podium rate (`P1 + P2` = **78.7%** of all wins).
- **BP4:** Under `timeMillis <= 60000`, Mercedes (**23.180s**), Red Bull (**23.279s**), and Ferrari (**23.342s**) lead large-sample median pit-lane times; including `> 60s` stops (`514` rows, max `3,069.017s`) inflates means **4x–6x** while medians shift `< 0.3s`.

---

**BP5 implementation status:** The fifth business problem has been added to the project scope. Four Compass-ready, read-only aggregation pipelines and validation guidance are documented in `documentation/phase-4/business_problem_5_circuit_analysis.md`. BP5 has **not yet been executed** against the local MongoDB instance; no BP5 findings, JSON exports or charts are claimed as complete.\n\n## 5. Repository Structure & Reproducibility

- `requirements/` — Course requirements, scope, business problems, checklist, team roles.
- `documentation/` — Complete Phase 1, Phase 2, Phase 3 reports, draft final report, and Viva guide.
- `database/` — Schema design, indexes, `$lookup` validation, and MongoDB Compass instructions.
- `queries/` & `outputs/` — 16 executed MongoDB aggregation pipelines and verified JSON outputs for BP1–BP4; BP5 Compass query specifications are documented separately pending local execution.
- `visualisations/charts/` — 6 analytical charts generated from MongoDB outputs.
- `scripts/` — Reproducible filtering, import/indexing, aggregation, and chart scripts.
- `presentation/` — Slide deck outline and speaker notes for final submission.
- `references/` — F1DB `v2026.23.0` source & CC BY 4.0 attribution.

**Reproducing Locally:** Download F1DB `v2026.23.0` CSVs from [f1db/f1db releases](https://github.com/f1db/f1db/releases), run `scripts/phase1_filter_and_audit.py`, start local `mongod`, run `scripts/phase2_import_and_validate.py`, then inspect in MongoDB Compass or run `scripts/phase3/phase3_run_aggregations.py`.

---

## 6. Collaboration Guidelines & AI-Use Disclosure

- **Branching:** Keep `main` stable; create feature branches (`feature/<name>-<topic>`) and use Pull Requests for changes. Never force-push or commit `.env`, `.mongo-data/`, or raw F1DB archives.
- **AI-Use Disclosure:** AI assistance (Antigravity / Gemini) was used for data auditing scripts, MongoDB pipeline structuring, documentation drafting, and chart generation. All reported numbers come from executed MongoDB queries, and all five group members are responsible for understanding and defending the work.
