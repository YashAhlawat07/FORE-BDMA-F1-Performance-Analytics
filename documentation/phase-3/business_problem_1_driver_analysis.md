# Business Problem 1: Driver Performance and Consistency Management

**Central Question:** How can historical race results (`2015–2026`) evaluate driver performance, consistency, points accumulation, and season-by-season progression?  
**Collections Used:** `race_results` (5,207 docs), `drivers` (59 docs).  

## Managerial problem and decision supported

**Managerial challenge:** Teams need to evaluate drivers beyond headline wins and podiums. Uneven points contributions, inconsistent finishes and non-finishes make it difficult to assess a driver's reliability and contribution to season-long team performance.

**Decision supported:** Compare drivers using points contribution, points per start, top-10 consistency, classified-finish and DNF indicators, while recognising that car competitiveness affects every result. This analysis supports performance assessment; it does not independently determine recruitment or contract decisions.

**MongoDB Queries:** `BP1_Q1`, `BP1_Q2`, `BP1_Q3`, `BP1_Q4` (outputs in `project/documentation/phase-3/outputs/`).

---

## 1. Metric Definitions & Null/Status Treatment
- **Starts:** Entries where `positionText` is not `"DNS"` or `"DNP"`.
- **Classified Finishes:** Rows where `positionNumber != null` (excludes `DNF`, `DNS`, `DNP`, `DSQ`, `NC`—never treated as `0`).
- **Total GP Points:** Sum of `$ifNull: ["$points", 0]` in `race_results` (excludes Sprint points, unlike `driver_standings.points`).
- **Points per Start:** `totalGPPoints / starts` (normalises for different career lengths and season race counts).
- **Average & Std Dev Finishing Position:** `$avg` and `$stdDevPop` over classified finishes only (`positionNumber != null`).

---

## 2. Key Findings (Verified MongoDB Outputs)

### A. Driver Leaderboard (`BP1_Q1`)
| Rank | Driver | Starts | Classified | DNF | Wins | Podiums | Total GP Pts | Pts / Start | Avg Finish |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | **Lewis Hamilton** | 255 | 241 | 12 | 73 | 139 | **3,725.5** | **14.61** | 3.69 |
| 2 | **Max Verstappen** | 256 | 224 | 32 | **76** | **141** | **3,622.5** | 14.15 | **3.62** |
| 3 | **Charles Leclerc** | 194 | 169 | 23 | 9 | 56 | 1,816.0 | 9.36 | 5.47 |
| 4 | **Valtteri Bottas** | 230 | 198 | 32 | 10 | 61 | 1,598.0 | 6.95 | 8.15 |
| 5 | **Lando Norris** | 174 | 161 | 12 | 14 | 51 | 1,595.0 | 9.17 | 6.21 |
| 6 | **Sebastian Vettel** | 160 | 144 | 15 | 14 | 56 | 1,480.0 | 9.25 | 6.19 |
| 7 | **Sergio Pérez** | 230 | 207 | 23 | 6 | 35 | 1,397.0 | 6.07 | 8.15 |
| 8 | **Carlos Sainz Jr.** | 252 | 212 | 40 | 4 | 29 | 1,268.5 | 5.03 | 8.28 |

### B. Consistency & Points-Without-Frequent-Wins (`BP1_Q2`, min 50 starts)
- **Top-10 Finish Rate:** **Lewis Hamilton** leads at **92.2%** (235/255 starts; `stdDevFinishPos = 2.96`, `dnfRate = 4.7%`), followed by **Max Verstappen** (**83.6%**, `dnfRate = 12.5%`), **Lando Norris** (**80.5%**, `dnfRate = 6.9%`), **Oscar Piastri** (**79.1%**, `dnfRate = 5.5%`), and **Charles Leclerc** (**78.4%**, `dnfRate = 11.9%`).
- **Consistent Scorers Without Frequent Wins:** **Carlos Sainz Jr.** (252 starts, 4 wins, 1,268.5 pts), **Sergio Pérez** (230 starts, 6 wins, 1,397 pts), and **Felipe Massa** (59 starts, 0 wins, **66.1%** top-10 rate, `stdDev = 3.64`) show strong points-scoring reliability despite limited wins.

### C. Season-by-Season Progression (`BP1_Q3`)
- **Chart:** ![Driver Points & Efficiency](file:///c:/Users/yasha/DBMS-Individual-Assignment-1/project/documentation/phase-3/charts/bp1_driver_points_and_efficiency.png)
- **Season Trends:** ![Driver Season Trends](file:///c:/Users/yasha/DBMS-Individual-Assignment-1/project/documentation/phase-3/charts/bp1_driver_season_trends.png)

---

## 3. Interpretation, Recommendation & Limitations
- **Finding → Interpretation:** Hamilton leads in total GP points (`3,725.5`) and top-10 consistency (`92.2%`), while Verstappen leads in wins (`76`), podiums (`141`), and average classified finish (`3.62`). Separating `DNF` from `DNS`/`DSQ` reveals that Verstappen's higher `DNF` count (`32` vs. Hamilton's `12`) partly explains why Hamilton edges him in total GP points despite fewer wins.
- **Recommendation:** Teams assessing driver performance should track **top-10 finish rate, classified-finish rate, DNF rate and `pointsPerStart`** alongside wins. These measures describe historical contribution and reliability, but should be interpreted alongside car competitiveness and team context.
- **Limitation:** Driver performance is heavily confounded by car competitiveness; `race_results` does not isolate driver skill from constructor machinery, and `2019–2024` includes the +1 fastest-lap bonus point.
