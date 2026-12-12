# Phase 2: Indexing Report

**Database:** `f1_analytics_2015_2026`  
**Verified via:** `mongosh` (`db[collection].getIndexes()`)

All unique indexes were created **after** confirming 0 duplicate keys across all 9 collections. Every index build succeeded without error.

---

## 1. Index Inventory (All 9 Collections)

| Collection | Index Name | Key Pattern | Unique? | Purpose |
|---|---|---|---|---|
| `drivers` | `uniq_driver_id` | `{ id: 1 }` | **Yes** | Primary lookup & `$lookup` target |
| `constructors` | `uniq_constructor_id` | `{ id: 1 }` | **Yes** | Primary lookup & `$lookup` target |
| `circuits` | `uniq_circuit_id` | `{ id: 1 }` | **Yes** | Primary lookup & `$lookup` target |
| `races` | `uniq_race_id` | `{ id: 1 }` | **Yes** | Primary lookup & `$lookup` target |
| `races` | `uniq_year_round` | `{ year: 1, round: 1 }` | **Yes** | Season/round filtering & uniqueness |
| `race_results` | `uniq_race_driver` | `{ raceId: 1, driverId: 1 }` | **Yes** | Enforces 1 entry per driver per race |
| `race_results` | `idx_year_driver` | `{ year: 1, driverId: 1 }` | No | Fast BP1/BP3 season-driver queries |
| `race_results` | `idx_year_constructor` | `{ year: 1, constructorId: 1 }` | No | Fast BP2 season-constructor queries |
| `qualifying_results` | `uniq_qual_race_driver` | `{ raceId: 1, driverId: 1 }` | **Yes** | Enforces 1 qualifying row per driver/race |
| `qualifying_results` | `idx_qual_year_driver` | `{ year: 1, driverId: 1 }` | No | Fast BP3 qualifying queries |
| `pit_stops` | `uniq_pit_race_driver_stop` | `{ raceId: 1, driverId: 1, stop: 1 }` | **Yes** | Enforces unique stop number per driver/race |
| `pit_stops` | `idx_pit_year_constructor` | `{ year: 1, constructorId: 1 }` | No | Fast BP4 team pit-stop queries |
| `pit_stops` | `idx_pit_year_race` | `{ year: 1, raceId: 1 }` | No | Fast BP4 race-level pit-stop queries |
| `driver_standings` | `uniq_ds_race_driver` | `{ raceId: 1, driverId: 1 }` | **Yes** | Enforces 1 standing per driver/round |
| `driver_standings` | `idx_ds_year_driver` | `{ year: 1, driverId: 1 }` | No | Fast BP1 standings queries |
| `constructor_standings` | `uniq_cs_race_constructor` | `{ raceId: 1, constructorId: 1 }` | **Yes** | Enforces 1 standing per team/round |
| `constructor_standings` | `idx_cs_year_constructor` | `{ year: 1, constructorId: 1 }` | No | Fast BP2 team standings queries |

*(Note: Every collection also retains MongoDB's default `_id_` index.)*
