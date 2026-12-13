# Business Problem 2: Constructor Competitiveness and Team Performance

**Central Question:** How do constructors compare in Grand Prix points, wins, podiums, consistency, and season-by-season competitiveness (`2015–2026`)?  
**Collections Used:** `race_results` (5,207 docs), `constructors` (23 docs), `drivers` (59 docs).  

## Managerial problem and decision supported

**Managerial challenge:** Constructor totals can hide differences in how consistently each car scores and how much each driver contributes. Teams need a fairer view of overall competitiveness than wins or total points alone.

**Decision supported:** Benchmark constructor points and results per race, points-scoring entry frequency, and the balance of contributions across both drivers. Historical results do not reveal budgets, cost-cap efficiency or financial return.

**MongoDB Queries:** `BP2_Q1`–`BP2_Q4` (JSON exports: [`outputs/constructor_performance/`](../../outputs/constructor_performance/)).

---

## 1. Key Findings (Verified MongoDB Outputs)

### A. Constructor Leaderboard (`BP2_Q1`)
| Rank | Constructor | Races | Entries | Wins | Podiums | Total GP Pts | Pts / Race | Points-Scoring Entry % |
|---:|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | **Mercedes** | 256 | 512 | **115** | **274** | **7,104.5** | **27.75** | **88.5%** |
| 2 | **Red Bull** | 256 | 512 | 85 | 198 | 5,682.5 | 22.20 | 78.3% |
| 3 | **Ferrari** | 256 | 512 | 29 | 169 | 5,197.5 | 20.30 | 81.4% |
| 4 | **McLaren** | 256 | 512 | 24 | 85 | 3,046.0 | 11.90 | 58.8% |
| 5 | **Williams** | 256 | 511 | 0 | 9 | 700.0 | 2.73 | 25.6% |
| 6 | **Force India** | 81 | 162 | 0 | 4 | 607.0 | 7.49 | 66.7% |

### B. Season-by-Season & Era Trends (`BP2_Q2` & `BP2_Q3`)
- **Chart:** ![Constructor Points and Trends](../../visualisations/charts/bp2_constructor_points_and_trends.png)
- **Era Shift (`2015–2021` vs. `2022–2026`):**
  - **Mercedes** dominated `2015–2021` (`~34+` pts/race in peak years), then declined in `2022–2026` (`~18.7` pts/race).
  - **Red Bull** and **McLaren** surged in `2022–2026`, with McLaren rising from midfield (`2015–2018`) to a championship contender in `2024–2026`.
  - **Ferrari** maintained high points-scoring consistency (`81.4%` of all race entries scored points), ranking 2nd in consistency behind Mercedes (`88.5%`) despite fewer wins (`29`) than Red Bull (`85`).

### C. Driver Contribution to Top 4 Constructors (`BP2_Q4`)
- **Red Bull:** Heavily anchored by **Max Verstappen**, who scored the majority of Red Bull's `5,682.5` GP points across 2016–2026.
- **Mercedes:** Balanced dual-driver scoring between **Lewis Hamilton**, **Valtteri Bottas**, **Nico Rosberg**, and **George Russell**.

---

## 2. Interpretation, Recommendation & Limitations
- **Finding → Interpretation:** Ferrari's `81.4%` points-scoring entry rate vs. Red Bull's `78.3%` shows that Ferrari consistently placed both cars in the top 10 even when Red Bull won more races (`85` vs. `29`).
- **Recommendation:** Teams targeting Constructors' Championship points should benchmark **points-scoring entry frequency** and **two-driver point balance** (`BP2_Q4`) rather than relying on a single lead driver.
- **Limitations:** Team rebrandings (Force India → Racing Point → Aston Martin; Toro Rosso → AlphaTauri → RB → Racing Bulls; Sauber → Alfa Romeo → Kick Sauber) split organisational continuity across distinct `constructorId`s. Season race counts (`17–24`) and the `2019–2024` fastest-lap point also require using `pointsPerRace` rather than raw totals. Budgets, cost-cap compliance, and sponsorship ROI cannot be inferred.
