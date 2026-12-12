# Methodology and Acceptance Criteria

Every analytical problem follows:
`Business problem → Business question → Relevant data → MongoDB aggregation → Actual output → Visualisation → Interpretation → Recommendation`

## Phase Acceptance Summary
- **Phase 1 (Data Assessment & Design):** 47 raw CSVs inventoried, 9 core collections filtered to `2015–2026`, missingness/keys/FKs audited, complete data dictionary and MongoDB Compass schema designed.
- **Phase 2 (MongoDB Implementation):** `f1_analytics_2015_2026` populated (`27,848` docs), BSON types & structural nulls verified, 10 unique + 7 supporting indexes built, 14 FK `$lookup` checks passed (`0` orphans).
- **Phase 3 (Business Analysis):** 16 MongoDB aggregation pipelines executed, 6 charts generated, 9 Phase 3 reports & Viva Q&A completed.
