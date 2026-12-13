# 7-Minute Presentation Speaking Script

**Project:** Formula 1 Performance Analytics: Driver, Constructor, Circuit and Race Strategy Analysis  
**Programme:** PGDM–BDA, FORE School of Management  
**Total speaking time:** 7 minutes (420 seconds)

| Slide | Presenter(s) | Time |
|---|---|---:|
| 1 — Title | Yash Ahlawat | 24 sec |
| 2 — Dataset & Methodology | Yash Ahlawat | 62 sec |
| 3 — BP1: Driver Performance | Bhanu Priya | 55 sec |
| 4 — BP2: Constructor Performance | Saahil Srivastava | 50 sec |
| 5 — BP3: Qualifying to Race Conversion | Shreya Khandelwal | 60 sec |
| 6 — BP4: Pit-stop Efficiency | Arpit Ganotra | 52 sec |
| 7 — BP5: Circuit Analysis | Arpit Ganotra | 52 sec |
| 8 — Conclusion & Recommendations | Shreya Khandelwal + Saahil Srivastava | 65 sec |
| **Total** |  | **420 sec** |

---

## Slide 1 — Title
**Presenter:** Yash Ahlawat · **Time:** 24 seconds

Good morning/afternoon Professor. Our group—Yash Ahlawat, Bhanu Priya, Saahil Srivastava, Shreya Khandelwal, and Arpit Ganotra—presents Formula 1 Performance Analytics: an empirical MongoDB study of driver, constructor, circuit, and race strategy performance across the 2015 to 2026 seasons.

## Slide 2 — Dataset & Methodology
**Presenter:** Yash Ahlawat · **Time:** 62 seconds

Slide 2 outlines how we moved from raw historical files to validated insights. Using the open-source F1DB v2026.23.0 dataset under the CC BY 4.0 licence, we scoped 47 source CSVs down to 9 referenced MongoDB collections covering 2015 through 2026—representing 256 Grands Prix, 27,848 documents, and 17 indexes, queried through 21 aggregation pipelines. Before running any analysis, we verified zero exact duplicates, zero orphan references across 14 MongoDB $lookup foreign-key checks, and preserved structural nulls so non-classified finishes never distort position averages. For transparency, live Compass GUI screenshots and a hosted Atlas Charts URL are not available, so we present our validated static exports. I now hand over to Bhanu for driver performance.

## Slide 3 — BP1: Driver Performance
**Presenter:** Bhanu Priya · **Time:** 55 seconds

Thank you, Yash. Slide 3 compares the two highest-scoring drivers of 2015–2026: Lewis Hamilton and Max Verstappen. Although Verstappen recorded more race wins at 76 and podiums at 141, Hamilton accumulated 3,725.5 Grand Prix points—103.0 points ahead—along with a higher 14.61 points per start. Looking at the table, Hamilton's lower 4.7% DNF rate and 92.2% top-10 finishing rate are consistent with his higher cumulative points total. We frame this descriptively rather than claiming DNF rate alone caused the gap, since Formula 1 finishes reflect driver consistency, scoring eras, and car reliability together. Next, Saahil will examine constructor performance.

## Slide 4 — BP2: Constructor Performance
**Presenter:** Saahil Srivastava · **Time:** 50 seconds

Thanks, Bhanu. Turning to constructors on Slide 4, Mercedes clearly led the 2015 to 2026 window with 7,104.5 Grand Prix points, 115 race wins, 27.75 points per race, and an 88.5% points-scoring entry rate. Red Bull ranks second in both total points at 5,682.5 and wins at 85. Equally interesting is Ferrari in third: despite winning 29 races compared with Red Bull's 85, Ferrari placed entries in the top ten 81.4% of the time—demonstrating how two-car scoring consistency supports long-term constructor totals. Shreya will now cover qualifying-to-race conversion.

## Slide 5 — BP3: Qualifying to Race Conversion
**Presenter:** Shreya Khandelwal · **Time:** 60 seconds

Thank you, Saahil. Slide 5 highlights just how decisive Saturday qualifying is. Across all 256 Grands Prix—with 255 pole-position starts and 256 second-place grid starts—pole sitters won 55.3% of the time and second place won 23.4%. Together, P1 and P2 produced 201 victories out of 256 races, giving the front row a 78.5% win share. Exceptions do occur, such as Max Verstappen's recovery at the 2026 São Paulo Grand Prix from P21 on the grid to P2 at the flag—a +19 net position movement. Importantly, +19 reflects net grid-to-finish position change rather than an overtaking count. Arpit will now take us through pit-stop efficiency and circuit analysis.

## Slide 6 — BP4: Pit-stop Efficiency
**Presenter:** Arpit Ganotra · **Time:** 52 seconds

Thank you, Shreya. On Slide 6, we analysed 9,117 pit stops, retaining 8,603 stops of 60 seconds or less for our primary benchmark while separating the 514 stops—5.64%—above 60 seconds. Because red-flag stoppages keep the pit-lane clock running and severely inflate arithmetic averages, median time gives a much more stable comparison. Among teams with at least 800 stops, Mercedes leads at 23.180 seconds, closely followed by Red Bull at 23.279 and Ferrari at 23.342 seconds. Crucially, these figures measure total pit-lane elapsed time from entry to exit, not just stationary tyre-change time.

## Slide 7 — BP5: Circuit Analysis
**Presenter:** Arpit Ganotra · **Time:** 52 seconds

Continuing to Slide 7 on circuit characteristics: across our 256 Grands Prix, conventional RACE tracks hosted 183 events across 23 circuits, STREET tracks hosted 66 races across 9 circuits, and ROAD venues accounted for just 7 races at a single circuit. Street circuits feature more corners per lap—18.68 average turns compared with 15.75 on permanent race circuits—and exhibit a higher 16.17% DNF rate versus 12.92%. Because ROAD represents only 7 races at 1 venue, we treat that category strictly as descriptive. I will now hand back to Shreya and Saahil to conclude.

## Slide 8 — Conclusion & Recommendations
**Presenters:** Shreya Khandelwal + Saahil Srivastava · **Time:** 65 seconds

**Shreya — 35 seconds:** To bring our five analyses together on Slide 8: first, driver evaluation should pair raw wins with points per start, top-10 consistency, and reliability. Second, constructor benchmarking should track scoring-entry consistency alongside wins and points. Third, race strategy must integrate qualifying grid leverage, median pit-lane execution, and circuit attrition profiles.

**Saahil — 30 seconds:** At the same time, we recognise our analytical boundaries: historical logs are descriptive rather than causal, pit times reflect full pit-lane transit, ROAD has a tiny seven-race sample, and net position gains do not equal overtakes. Overall, MongoDB enabled us to transform structured historical Formula 1 data into meaningful performance insights. Thank you.
