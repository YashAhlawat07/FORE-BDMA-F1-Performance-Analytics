# Phase 4 (BP5): Execution Report

**Project:** Formula 1 Performance Analytics: Driver, Constructor and Race Strategy Analysis  
**Business Problem:** BP5 — Circuit Characteristics and Their Influence on Race Outcomes  
**Database:** `f1_analytics_2015_2026` (MongoDB Community Server 8.0.4)  
**Period:** 2015–2026 inclusive (256 Grands Prix)

---

## 1. Pre-Analysis Database Verification

Verified directly against `f1_analytics_2015_2026` prior to running BP5 ([`bp5_pre_analysis_verification.json`](../../outputs/circuit_characteristics/bp5_pre_analysis_verification.json)):

- **Total documents:** 27,848 across nine collections.
- **Indexes:** 17 user-created indexes (+9 `_id_` indexes) intact.
- **Join integrity (`race_results.raceId` → `races.id`):** zero orphan documents.
- **Field and null checks:** `races.circuitType`, `races.courseLength` and `races.turns` have zero nulls. In `race_results`, `positionNumber` is null in 778 rows (714 DNF, 43 DNS, 17 DSQ, 2 DNP, 2 NC), and `gridPositionNumber` is null in 147 rows.

## 2. Specification and Execution Method

- **Specification:** The BP5 specification and work log are committed in [`business_problem_5_circuit_analysis.md`](./business_problem_5_circuit_analysis.md) and [`BP5_work_log_and_handover.md`](./BP5_work_log_and_handover.md).
- **Execution:** Read-only execution via [`phase4_bp5_run.py`](../../scripts/phase4/phase4_bp5_run.py) against the local MongoDB database. The corresponding pipelines are documented in [`bp5_query_library.md`](./bp5_query_library.md) for inspection and reproduction in MongoDB Compass.

## 3. Query Execution and Reconciliation

| Query ID | Source collection(s) | Output rows | Status | Output file |
|---|---|---:|---|---|
| `BP5_Q1_circuit_characteristics` | `races` | 3 | **PASS** (256 races reconciled) | [JSON](../../outputs/circuit_characteristics/BP5_Q1_circuit_characteristics.json) |
| `BP5_Q2_circuit_type_race_outcomes` | `race_results` + `races` | 3 | **PASS** (5,207 entries reconciled) | [JSON](../../outputs/circuit_characteristics/BP5_Q2_circuit_type_race_outcomes.json) |
| `BP5_Q3_circuit_type_position_changes` | `race_results` + `races` | 3 | **PASS** (4,319 valid classified starts) | [JSON](../../outputs/circuit_characteristics/BP5_Q3_circuit_type_position_changes.json) |
| `BP5_Q4A_track_length_bands` | `race_results` + `races` | 3 | **PASS** (256 races, 5,207 entries) | [JSON](../../outputs/circuit_characteristics/BP5_Q4A_track_length_bands.json) |
| `BP5_Q4B_turn_count_bands` | `race_results` + `races` | 3 | **PASS** (256 races, 5,207 entries) | [JSON](../../outputs/circuit_characteristics/BP5_Q4B_turn_count_bands.json) |

Combined export: [`bp5_summary.json`](../../outputs/circuit_characteristics/bp5_summary.json).

## 4. Interpretation Safeguards

- Podium, points-scoring and DNF rates use actual starts (entries less DNS and DNP); non-classified rate uses all entries.
- `positionsGained = gridPositionNumber - positionNumber`; it is net movement, not a count of overtakes.
- DNF is not interchangeable with DNS, DNP, DSQ or NC.
- Circuit type is confounded with venue, season, regulation, car performance and race events; results are descriptive, not causal.
- ROAD contains only seven Grands Prix at one venue and should not be generalised.
