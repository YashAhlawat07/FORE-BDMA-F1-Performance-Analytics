# Deliverable 1: Source Dataset Inventory & Verification

**Project:** Formula 1 Performance Analytics: Driver, Constructor and Race Strategy Analysis  
**Dataset:** F1DB — Formula 1 Database  
**Official Repository:** https://github.com/f1db/f1db  
**Official Releases:** https://github.com/f1db/f1db/releases  
**Verified Release Version:** F1DB `v2026.23.0`  
**Licence:** Creative Commons Attribution 4.0 International (CC BY 4.0)  
**Local Read-Only Path:** `project/data/raw/f1db-csv/`

---

## 1. Source & Version Verification

An independent read-only inspection of `project/data/raw/f1db-csv/` confirmed:

1. **Total CSV files:** 47 CSV files (consistent with F1DB CSV distribution).
2. **Season & Race Coverage:** `f1db-races.csv` contains **1,172** races spanning **1950 to 2026**, including **23** races in 2026. The final recorded race is `id=1172`, dated `2026-12-06` (*Formula 1 Etihad Airways Abu Dhabi Grand Prix 2026*), which matches F1DB release `v2026.23.0` (Round 23 of the 2026 season).
3. **No 2027 Alpha Data:** Maximum year across all race files is `2026`.
4. **Licence:** Published under **CC BY 4.0** by `marceloverdijk` on GitHub (`f1db/f1db`), permitting academic use with attribution.

---

## 2. Complete 47-File CSV Inventory

| # | CSV File | Records | Columns | Relevant to Project? | Reason |
|---|---|---:|---:|---|---|
| 1 | `f1db-chassis.csv` | 1,153 | 4 | No | Chassis metadata not required for the 4 approved business problems. |
| 2 | `f1db-circuits-layouts.csv` | 160 | 5 | No | Historical circuit layout changes; `f1db-circuits.csv` and `f1db-races.csv` suffice. |
| 3 | `f1db-circuits.csv` | 78 | 13 | **Yes** | **Core (`circuits`)**: Circuit metadata (name, country, length, turns) linked to `races`. |
| 4 | `f1db-constructors-chronology.csv` | 217 | 5 | No | Constructor lineage/renaming history; useful context only, not a core collection. |
| 5 | `f1db-constructors.csv` | 187 | 22 | **Yes** | **Core (`constructors`)**: Constructor reference data for Business Problems 2, 3, and 4. |
| 6 | `f1db-continents.csv` | 7 | 4 | No | Continent lookup table; not required for the 4 business problems. |
| 7 | `f1db-countries.csv` | 249 | 7 | No | Country lookup table; `countryId` strings are readable directly. |
| 8 | `f1db-drivers-family-relationships.csv` | 86 | 4 | No | Driver family links; out of scope for performance analytics. |
| 9 | `f1db-drivers.csv` | 921 | 32 | **Yes** | **Core (`drivers`)**: Driver reference data for Business Problems 1, 3, and 4. |
| 10 | `f1db-engine-manufacturers.csv` | 78 | 20 | No | Engine manufacturer totals; `engineManufacturerId` is already present in race tables. |
| 11 | `f1db-engines.csv` | 424 | 7 | No | Detailed engine specs; not required for the 4 business problems. |
| 12 | `f1db-entrants.csv` | 830 | 2 | No | Entrant/sponsor names; constructor identity suffices. |
| 13 | `f1db-grands-prix.csv` | 54 | 7 | No | Grand Prix master list; `officialName` and `grandPrixId` exist in `races`. |
| 14 | `f1db-races.csv` | 1,172 | 47 | **Yes** | **Core (`races`)**: Race calendar, year, round, date, circuit, laps, distance, formats. |
| 15 | `f1db-races-constructor-standings.csv` | 10,742 | 11 | **Yes** | **Core (`constructor_standings`)**: Round-by-round constructor points & standings (BP2). |
| 16 | `f1db-races-driver-of-the-day-results.csv` | 934 | 12 | No | Fan-voted Driver of the Day; boolean flag already in `race_results`. |
| 17 | `f1db-races-driver-standings.csv` | 21,735 | 10 | **Yes** | **Core (`driver_standings`)**: Round-by-round driver points & standings (BP1). |
| 18 | `f1db-races-fastest-laps.csv` | 17,343 | 18 | No | Detailed fastest-lap rankings; `fastestLap` flag already in `race_results`. |
| 19 | `f1db-races-free-practice-1-results.csv` | 16,318 | 18 | No | Free Practice 1 results; out of scope for approved business problems. |
| 20 | `f1db-races-free-practice-2-results.csv` | 15,728 | 18 | No | Free Practice 2 results; out of scope. |
| 21 | `f1db-races-free-practice-3-results.csv` | 9,043 | 18 | No | Free Practice 3 results; out of scope. |
| 22 | `f1db-races-free-practice-4-results.csv` | 706 | 18 | No | Historical Free Practice 4 (not used in 2015–2026); out of scope. |
| 23 | `f1db-races-pit-stops.csv` | 22,867 | 15 | **Yes** | **Core (`pit_stops`)**: Pit-stop lap, stop number, and duration (BP4). |
| 24 | `f1db-races-pre-qualifying-results.csv` | 647 | 24 | No | Pre-qualifying (historical pre-1993); out of scope. |
| 25 | `f1db-races-qualifying-1-results.csv` | 7,707 | 24 | No | Legacy Qualifying 1 session (pre-2006); out of scope. |
| 26 | `f1db-races-qualifying-2-results.csv` | 7,541 | 24 | No | Legacy Qualifying 2 session (pre-2006); out of scope. |
| 27 | `f1db-races-qualifying-results.csv` | 27,214 | 24 | **Yes** | **Core (`qualifying_results`)**: Q1/Q2/Q3 times and qualifying positions (BP3). |
| 28 | `f1db-races-race-results.csv` | 27,797 | 34 | **Yes** | **Core (`race_results`)**: Race finishing position, grid, points, laps, status (BP1–3). |
| 29 | `f1db-races-sprint-qualifying-results.csv` | 488 | 24 | No | Sprint qualifying (2021+); not part of core Grand Prix qualifying-to-race scope. |
| 30 | `f1db-races-sprint-race-results.csv` | 612 | 34 | No | Sprint race results (2021+); noted as a historical limitation in points comparisons. |
| 31 | `f1db-races-sprint-starting-grid-positions.csv` | 611 | 17 | No | Sprint starting grid; out of scope. |
| 32 | `f1db-races-starting-grid-positions.csv` | 26,034 | 17 | No | Grid penalties detail; `gridPositionNumber` & `qualificationPositionNumber` exist in `race_results`. |
| 33 | `f1db-races-warming-up-results.csv` | 7,683 | 18 | No | Legacy warm-up sessions (pre-2003); out of scope. |
| 34 | `f1db-seasons.csv` | 77 | 1 | No | List of years 1950–2026; redundant with `races.year`. |
| 35 | `f1db-seasons-constructors.csv` | 1,079 | 19 | No | Pre-aggregated season constructor stats; we compute from `race_results` & standings. |
| 36 | `f1db-seasons-constructor-standings.csv` | 721 | 8 | No | Final season constructor standings; derivable from `constructor_standings` final round. |
| 37 | `f1db-seasons-drivers.csv` | 3,421 | 19 | No | Pre-aggregated season driver stats; we compute from `race_results` & standings. |
| 38 | `f1db-seasons-driver-standings.csv` | 1,683 | 7 | No | Final season driver standings; derivable from `driver_standings` final round. |
| 39 | `f1db-seasons-engine-manufacturers.csv` | 560 | 18 | No | Season engine manufacturer stats; out of scope. |
| 40 | `f1db-seasons-entrants.csv` | 1,799 | 3 | No | Season entrant list; out of scope. |
| 41 | `f1db-seasons-entrants-chassis.csv` | 2,292 | 5 | No | Season entrant-chassis mapping; out of scope. |
| 42 | `f1db-seasons-entrants-constructors.csv` | 1,925 | 4 | No | Season entrant-constructor mapping; out of scope. |
| 43 | `f1db-seasons-entrants-drivers.csv` | 3,887 | 8 | No | Season entrant-driver mapping; out of scope. |
| 44 | `f1db-seasons-entrants-engines.csv` | 2,027 | 5 | No | Season entrant-engine mapping; out of scope. |
| 45 | `f1db-seasons-entrants-tyre-manufacturers.csv` | 1,955 | 5 | No | Season entrant-tyre mapping; out of scope. |
| 46 | `f1db-seasons-tyre-manufacturers.csv` | 160 | 15 | No | Season tyre manufacturer stats; out of scope. |
| 47 | `f1db-tyre-manufacturers.csv` | 9 | 16 | No | Tyre manufacturer reference (Pirelli is sole supplier 2015–2026). |

---

## 3. Core Collection Sufficiency Assessment

The **9 selected core collections** (`drivers`, `constructors`, `circuits`, `races`, `race_results`, `qualifying_results`, `pit_stops`, `driver_standings`, `constructor_standings`) are **sufficient** to address all four approved business problems without expanding scope in Phase 1.

*Note:* If Sprint race points or grid-penalty causes become a focus in later phases, `f1db-races-sprint-race-results.csv` and `f1db-races-starting-grid-positions.csv` are available in the raw archive, but they are **not required** for the core Grand Prix scope and are excluded pending explicit approval.
