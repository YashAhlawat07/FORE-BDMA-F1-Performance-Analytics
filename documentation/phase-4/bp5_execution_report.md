# Phase 4 (BP5): Execution Report

**Project:** Formula 1 Performance Analytics: Driver, Constructor and Race Strategy Analysis  
**Business Problem:** BP5 — Circuit Characteristics and Their Influence on Race Outcomes  
**Database:** `f1_analytics_2015_2026` (`127.0.0.1:27017`, MongoDB `8.0.4`)  
**Period:** 2015–2026 inclusive (`256` Grands Prix)

---

## 1. Pre-Analysis Database Verification
Verified directly against `f1_analytics_2015_2026` prior to running BP5 ([`bp5_pre_analysis_verification.json`](../../outputs/circuit_characteristics/bp5_pre_analysis_verification.json)):
- **Total Documents:** **27,848** across all **9** collections (`drivers`: 59, `constructors`: 23, `circuits`: 33, `races`: 256, `race_results`: 5,207, `qualifying_results`: 5,190, `pit_stops`: 9,117, `driver_standings`: 5,364, `constructor_standings`: 2,599).
- **Indexes:** **17** user-created indexes (+9 `_id_` indexes) intact.
- **Join Integrity (`race_results.raceId` → `races.id`):** **0** orphan documents.
- **Field & Null Checks:** `races.circuitType`, `races.courseLength`, `races.turns` have **0** nulls. In `race_results`, `positionNumber` is null in `778` rows (`714` DNF, `43` DNS, `17` DSQ, `2` DNP, `2` NC), and `gridPositionNumber` is null in `147` rows.

---

## 2. Specification Note & Execution Method
- **Local Spec Availability:** `documentation/phase-4/business_problem_5_circuit_analysis.md` and `BP5_work_log_and_handover.md` were not present in the local workspace (as noted in instructions, the separate GitHub draft PR was not touched). Therefore, `BP5_Q1` through `BP5_Q4A/B` were authored directly from Section 5 requirements and validated against live database distributions.
- **Execution Method:** Executed read-only via [`phase4_bp5_run.py`](../../scripts/phase4/phase4_bp5_run.py) against `127.0.0.1:27017` (all pipelines are also Compass-ready in [`bp5_query_library.md`](./bp5_query_library.md)).

---

## 3. Query Execution & Reconciliation Status

| Query ID | Source Collection(s) | Output Rows | Status | Output File |
|---|---|---:|---|---|
| `BP5_Q1_circuit_characteristics` | `races` | 3 | **PASS** (256 races reconciled) | [`BP5_Q1_circuit_characteristics.json`](../../outputs/circuit_characteristics/BP5_Q1_circuit_characteristics.json) |
| `BP5_Q2_circuit_type_race_outcomes` | `race_results` + `races` | 3 | **PASS** (5,207 entries reconciled) | [`BP5_Q2_circuit_type_race_outcomes.json`](../../outputs/circuit_characteristics/BP5_Q2_circuit_type_race_outcomes.json) |
| `BP5_Q3_circuit_type_position_changes` | `race_results` + `races` | 3 | **PASS** (4,319 valid classified starts) | [`BP5_Q3_circuit_type_position_changes.json`](../../outputs/circuit_characteristics/BP5_Q3_circuit_type_position_changes.json) |
| `BP5_Q4A_track_length_bands` | `race_results` + `races` | 3 | **PASS** (256 races, 5,207 entries) | [`BP5_Q4A_track_length_bands.json`](../../outputs/circuit_characteristics/BP5_Q4A_track_length_bands.json) |
| `BP5_Q4B_turn_count_bands` | `race_results` + `races` | 3 | **PASS** (256 races, 5,207 entries) | [`BP5_Q4B_turn_count_bands.json`](../../outputs/circuit_characteristics/BP5_Q4B_turn_count_bands.json) |

*(Combined export: [`bp5_summary.json`](../../outputs/circuit_characteristics/bp5_summary.json))*
