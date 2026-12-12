# BP5 MongoDB Compass Query Pack

Database: `f1_analytics_2015_2026`  
Collections: `races`, `race_results`, optional `circuits` / `qualifying_results`  
Period: 2015–2026 inclusive.

The full four pipelines, business questions, field definitions, denominator choices, caveats and validation instructions are maintained in [Business Problem 5: Circuit Characteristics and Their Influence on Race Outcomes](../../documentation/phase-4/business_problem_5_circuit_analysis.md).

| Query ID | Analysis | Collection(s) | Intended output |
|---|---|---|---|
| BP5_Q1 | Calendar profile by circuit type | `races` | Grand Prix count, unique circuit count, average/min/max lap length and turns |
| BP5_Q2 | Driver race outcomes by circuit type | `race_results` + `races` | Classified finish, podium, points-scoring and non-classified entry rates |
| BP5_Q3 | Net grid-to-finish movement by circuit type | `race_results` + `races` | Average/median positions gained and entries gaining/losing/holding places |
| BP5_Q4 | Lap length and turn-count bands vs position movement | `race_results` + `races` | Classified starts, distinct Grands Prix and average/median net position movement |

**Execution status:** Not yet executed against the local MongoDB instance. No JSON output or chart is represented as completed. Execute each pipeline in Compass and save exports under `outputs/business-problem-5/` only after validating counts and joins.
