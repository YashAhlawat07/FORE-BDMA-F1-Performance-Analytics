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

**Git repository evidence:** The execution script, five JSON exports and six BP5 charts are not yet committed in this branch. The written findings reflect the completed local audit, but the repository is not yet independently reproducible for BP5. Add those original artifacts before treating the PR as complete.
