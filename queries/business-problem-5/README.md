# BP5 MongoDB Query Pack

**Database used for local analysis:** `f1_analytics_2015_2026`  
**Atlas copy:** `F1_analytics_2015-2026`  
**Collections:** `races`, `race_results`  
**Period:** 2015–2026 inclusive.

The full business question, field definitions, corrected denominators, five output pipelines and interpretation safeguards are documented in [BP5 Circuit Characteristics and Race Preparation](../../documentation/phase-4/business_problem_5_circuit_analysis.md).

| Query ID | Analysis | Collection(s) | Main output |
|---|---|---|---|
| BP5_Q1 | Calendar profile by circuit type | `races` | GP count, unique circuits, average lap length and turns |
| BP5_Q2 | Outcomes and reliability by circuit type | `race_results` + `races` | Actual starts, podium/points/DNF rates of starts, non-classified rate of entries |
| BP5_Q3 | Net grid-to-finish movement by circuit type | `race_results` + `races` | Gained/lost/no-change counts and average movement among eligible classified starts |
| BP5_Q4A | Outcomes by lap-length band | `race_results` + `races` | Race/entry/start counts, DNF rate of starts, average net position movement |
| BP5_Q4B | Outcomes by turn-count band | `race_results` + `races` | Race/entry/start counts, DNF rate of starts, average net position movement |

## Execution and evidence status

**Analytical execution:** Completed locally using the Phase 4 read-only script. The BP5_Q2 and BP5_Q4 rates were reconciled to use actual starts (entries less DNS and DNP) as their DNF/podium/points denominator. Non-classified rate remains entry-based. BP5_Q4 uses the final bands: lap length under 4.5 km, 4.5–5.5 km, over 5.5 km; turns 14 or fewer, 15–18, 19 or more.

**Git repository evidence:** Complete. All Phase 4 artifacts are committed in this branch:

- **Execution script:** [`phase4_bp5_run.py`](../../scripts/phase4/phase4_bp5_run.py)
- **Chart generation script:** [`phase4_bp5_charts.py`](../../scripts/phase4/phase4_bp5_charts.py)
- **JSON outputs:**
  - [`BP5_Q1_circuit_characteristics.json`](../../outputs/circuit_characteristics/BP5_Q1_circuit_characteristics.json)
  - [`BP5_Q2_circuit_type_race_outcomes.json`](../../outputs/circuit_characteristics/BP5_Q2_circuit_type_race_outcomes.json)
  - [`BP5_Q3_circuit_type_position_changes.json`](../../outputs/circuit_characteristics/BP5_Q3_circuit_type_position_changes.json)
  - [`BP5_Q4A_track_length_bands.json`](../../outputs/circuit_characteristics/BP5_Q4A_track_length_bands.json)
  - [`BP5_Q4B_turn_count_bands.json`](../../outputs/circuit_characteristics/BP5_Q4B_turn_count_bands.json)
  - [`bp5_summary.json`](../../outputs/circuit_characteristics/bp5_summary.json)
  - [`bp5_pre_analysis_verification.json`](../../outputs/circuit_characteristics/bp5_pre_analysis_verification.json)
- **Charts:**
  - [`bp5_1_races_by_circuit_type.png`](../../visualisations/charts/bp5_1_races_by_circuit_type.png)
  - [`bp5_2_avg_finish_by_circuit_type.png`](../../visualisations/charts/bp5_2_avg_finish_by_circuit_type.png)
  - [`bp5_3_podium_and_nc_rate_by_circuit_type.png`](../../visualisations/charts/bp5_3_podium_and_nc_rate_by_circuit_type.png)
  - [`bp5_4_positions_gained_by_circuit_type.png`](../../visualisations/charts/bp5_4_positions_gained_by_circuit_type.png)
  - [`bp5_5_track_length_vs_positions_gained.png`](../../visualisations/charts/bp5_5_track_length_vs_positions_gained.png)
  - [`bp5_6_turns_vs_positions_gained.png`](../../visualisations/charts/bp5_6_turns_vs_positions_gained.png)
