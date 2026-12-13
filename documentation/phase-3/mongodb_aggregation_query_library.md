# MongoDB Aggregation Query Library (Phase 3)

**Database:** `f1_analytics_2015_2026`  
**Total Executed Pipelines:** **16** (4 per business problem)  
**Full JSON Exports:** [`outputs/driver_performance/`](../../outputs/driver_performance/), [`outputs/constructor_performance/`](../../outputs/constructor_performance/), [`outputs/qualifying_race_conversion/`](../../outputs/qualifying_race_conversion/), [`outputs/pit_stop_efficiency/`](../../outputs/pit_stop_efficiency/)  
**Execution Script:** [phase3_run_aggregations.py](../../scripts/phase3/phase3_run_aggregations.py)

---

## 1. Business Problem 1 Queries (`race_results` + `drivers`)

### Query ID: `BP1_Q1_driver_leaderboard`
- **Business Question:** Which drivers accumulated the most GP points, wins, podiums, and best `pointsPerStart` during 2015–2026?
- **Source Collections:** `race_results`, `drivers`
- **Key Stages:** `$group` (by `driverId`, using `$ifNull: ["$points", 0]` and `$avg: "$positionNumber"` over non-null finishes) → `$lookup` (`drivers`) → `$unwind` → `$project` → `$sort` (`totalGPPoints: -1`) → `$limit: 20`.
- **Actual Output (Top 3 of 20):**
  1. Lewis Hamilton: `3,725.5` pts, `73` wins, `139` podiums, `14.61` pts/start, `3.69` avg finish.
  2. Max Verstappen: `3,622.5` pts, `76` wins, `141` podiums, `14.15` pts/start, `3.62` avg finish.
  3. Charles Leclerc: `1,816.0` pts, `9` wins, `56` podiums, `9.36` pts/start, `5.47` avg finish.
- **Interpretation & Recommendation:** Separates `DNF` from `DNS`/`DSQ`/`NC`; use `pointsPerStart` alongside totals when comparing drivers with different career lengths.

### Query ID: `BP1_Q2_driver_consistency_min50`
- **Business Question:** Which drivers (min 50 starts) show the strongest finishing consistency and points-scoring reliability?
- **Key Stages:** `$group` (computing `top10Finishes`, `classifiedFinishes`, `dnfCount`, `$stdDevPop: "$positionNumber"`) → `$match: { starts: { $gte: 50 } }` → `$lookup` → `$project` → `$sort`.
- **Actual Output (Top 3 of 29):** Hamilton (`92.2%` top-10, `stdDev 2.96`), Verstappen (`83.6%`, `stdDev 3.50`), Norris (`80.5%`, `stdDev 4.27`).

### Query ID: `BP1_Q3_driver_season_trends_top6`
- **Business Question:** How does performance change across seasons for top drivers?
- **Key Stages:** `$match` (6 selected drivers) → `$group` by `{ year, driverId }` → `$lookup` → `$project` → `$sort`.
- **Actual Output:** **60** driver-season rows (`2015–2026`), plotted in `bp1_driver_season_trends.png`.

### Query ID: `BP1_Q4_driver_finish_distribution_top10`
- **Business Question:** How are finishing positions and non-finishes distributed across top 10 drivers?
- **Key Stages:** `$match` (10 drivers) → `$group` (buckets: `pos1`, `pos2_3`, `pos4_10`, `pos11Plus`, `dnf`, `otherNonFinish`) → `$lookup` → `$sort`.
- **Actual Output:** **10** rows exported to `BP1_Q4_driver_finish_distribution_top10.json`.

---

## 2. Business Problem 2 Queries (`race_results` + `constructors` + `drivers`)

### Query ID: `BP2_Q1_constructor_leaderboard`
- **Business Question:** Which constructors accumulated the most GP points, wins, podiums, and highest `pointsPerRace`?
- **Key Stages:** `$group` by `constructorId` (using `$addToSet: "$raceId"` for exact race count) → `$lookup` (`constructors`) → `$project` → `$sort`.
- **Actual Output (Top 3 of 23):** Mercedes (`7,104.5` pts, `115` wins, `27.75` pts/race, `88.5%` scoring entries), Red Bull (`5,682.5` pts, `85` wins), Ferrari (`5,197.5` pts, `29` wins, `81.4%` scoring entries).

### Query ID: `BP2_Q2_constructor_season_trends`
- **Business Question:** How did constructor competitiveness evolve season-by-season?
- **Key Stages:** `$group` by `{ year, constructorId }` → `$lookup` → `$project` (`pointsPerRace`) → `$sort`.
- **Actual Output:** **122** constructor-season rows (`2015–2026`), plotted in `bp2_constructor_points_and_trends.png`.

### Query ID: `BP2_Q3_constructor_era_comparison`
- **Business Question:** How do teams compare between `2015–2021` and `2022–2026`?
- **Key Stages:** `$addFields` (`era`) → `$group` by `{ constructorId, era }` → `$lookup` → `$project` → `$sort`.
- **Actual Output:** **33** constructor-era rows exported to `BP2_Q3_constructor_era_comparison.json`.

### Query ID: `BP2_Q4_driver_contribution_top4_teams`
- **Business Question:** How do individual drivers contribute to top 4 constructors' points?
- **Key Stages:** `$match` (`mercedes`, `red-bull`, `ferrari`, `mclaren`) → `$group` by `{ constructorId, driverId }` → `$lookup` (`drivers`) → `$sort`.
- **Actual Output:** **28** constructor-driver rows exported to `BP2_Q4_driver_contribution_top4_teams.json`.

---

## 3. Business Problem 3 Queries (`race_results` + `qualifying_results` + `races` + `drivers` + `constructors`)

### Query ID: `BP3_Q1_driver_conversion_min50` *(Two-Field `$lookup`)*
- **Business Question:** Which drivers gain or lose positions from starting grid to classified finish (min 50 classified starts)?
- **Key Stages:** `$match` (`positionNumber != null` and `gridPositionNumber != null`) → `$lookup` (`qualifying_results` using `let: { rId: "$raceId", dId: "$driverId" }` and `$expr` matching both) → `$unwind` → `$addFields` (`calcGained = gridPositionNumber - positionNumber`) → `$group` → `$match` (`>= 50`) → `$lookup` (`drivers`) → `$sort`.
- **Actual Output (27 drivers):** Top gainers: Marcus Ericsson (`+2.97`), Lance Stroll (`+2.33`); lowest: Valtteri Bottas (`-0.03`), Lando Norris (`+0.02`).

### Query ID: `BP3_Q2_constructor_conversion` *(Two-Field `$lookup`)*
- **Business Question:** How does qualifying-to-race conversion vary across constructors?
- **Actual Output (23 constructors):** Exported to `BP3_Q2_constructor_conversion.json`.

### Query ID: `BP3_Q3_grid_vs_finish_by_slot`
- **Business Question:** What is the relationship between starting grid slot (`P1–P20`) and finishing position / win rate / podium rate?
- **Actual Output (20 slots):** `P1` = `55.3%` win rate, `82.0%` podium rate, `1.97` avg finish; `P2` = `23.4%` win rate, `71.5%` podium rate.

### Query ID: `BP3_Q4_top_recoveries_and_losses`
- **Business Question:** Which individual races show the strongest recovery drives?
- **Actual Output (Top 10):** Led by Max Verstappen (`+19`, P21 → P2, 2026 São Paulo GP), followed by 4 drives of `+18` (Vettel 2019 Germany, Antonelli 2026 Italy, Verstappen 2021 Russia, Hamilton 2016 Belgium).

---

## 4. Business Problem 4 Queries (`pit_stops` + `constructors` + `drivers`)

### Query ID: `BP4_Q1_constructor_pit_primary_le60s`
- **Business Question:** Which constructors achieve the lowest median pit-lane time (`timeMillis <= 60000`)?
- **Key Stages:** `$match: { timeMillis: { $lte: 60000 } }` → `$group` (using `$median`, `$avg`, `$min`, `$max`, `$stdDevPop`) → `$lookup` (`constructors`) → `$project` (ms → sec) → `$sort: { medianSec: 1 }`.
- **Actual Output (23 constructors):** Among major teams (`>= 800` stops): Mercedes (`23.180s`, `stdDev 4.120s`), Red Bull (`23.279s`, `stdDev 4.189s`), Ferrari (`23.342s`, `stdDev 4.360s`), McLaren (`23.567s`, `stdDev 5.000s`).

### Query ID: `BP4_Q2_constructor_pit_sensitivity_all`
- **Business Question:** How do all-record medians and means compare when `> 60s` stops are included?
- **Actual Output (23 constructors):** Shows all-stops means inflate to `91s–141s` while medians shift `< 0.7s`.

### Query ID: `BP4_Q3_pit_season_trends`
- **Business Question:** How do pit-lane times and `> 60s` stop shares vary across `2015–2026`?
- **Actual Output (12 seasons):** Primary median stayed `23.3s–24.2s`; `> 60s` share peaked in `2021` (`13.78%`) and `2020` (`10.44%`), with `0%` in `2025`.

### Query ID: `BP4_Q4_driver_pit_top_teams_le60s`
- **Business Question:** How consistent are pit-lane times across drivers within the same top constructor (`>= 50` stops)?
- **Actual Output (20 driver-team pairs):** Intra-team medians cluster within `~0.3s–0.5s`, confirming team-level operational consistency.
