# C. Risk Register

PA2, Online Doctor Appointment System. Version 1.0, 21 December 2026. Authors: Yerkegali Yergali, Aigerim Askarova. Supervisor: Zhibek Sarsenova.

The three risks of Sketch 3 are expanded to ten. Risks are ranked by expected cost.

**Rate.** Cost of one hour of work = **2,508 KZT**: average hourly wage of one employee in Kazakhstan in 2026 according to the Bureau of National Statistics (stat.gov.kz, publication on wages, https://stat.gov.kz/ru/industries/labor-and-income/stat-wags/publications/352971/, accessed 21 Dec 2026). 

**Probability** is a team estimate (no historical data of this team); it is stated as such for each risk. **Financial estimate = probability x impact in hours x rate.**

| Rank | ID | Risk | Cause | Consequence | Probability | Impact (h) | Impact (KZT) | Financial estimate: calculation | Owner |
|------|----|------|-------|-------------|-------------|------------|--------------|---------------------------------|-------|
| 1 | R-1 | Schedule overrun | Team of two, parallel courses and deadlines, MVP with several modules | Evaluation of RQ1 and RQ2 is cut or delayed; MVP incomplete at the defence | 0.50 | 40 | 100,320 | 0.50 x 40 h x 2,508 = 20.0 h x 2,508 = **50,160 KZT** | Aigerim Askarova |
| 2 | R-4 | A team member is unavailable for one week or more | Illness, exams, other courses | Half of the weekly capacity (15 h per week) is lost; work of the absent member is not done | 0.30 | 30 | 75,240 | 0.30 x 30 h x 2,508 = 9.0 h x 2,508 = **22,572 KZT** | Aigerim Askarova |
| 3 | R-3 | Ranking does not beat the baseline | Weights 0.6 / 0.3 / 0.1 not tuned; synthetic data too uniform | Success criterion (b) fails; weights are tuned and 500 requests are repeated | 0.30 | 20 | 50,160 | 0.30 x 20 h x 2,508 = 6.0 h x 2,508 = **15,048 KZT** | Yerkegali Yergali |
| 4 | R-6 | Frontend and backend do not fit together | API contract changes during the sprint | Rework of screens and endpoints | 0.40 | 12 | 30,096 | 0.40 x 12 h x 2,508 = 4.8 h x 2,508 = **12,038 KZT** | Aigerim Askarova |
| 5 | R-5 | Performance targets are not met | Slot generation on request is slow for 100 doctors; ORM overhead | NFR-2 or NFR-3 fails; caching and query tuning needed | 0.30 | 16 | 40,128 | 0.30 x 16 h x 2,508 = 4.8 h x 2,508 = **12,038 KZT** | Yerkegali Yergali |
| 6 | R-2 | Booking protection unstable under load | Hold, lock and constraint interact; races or holds not released | Double booking or server errors in the test with 100 simultaneous requests; redesign of booking | 0.15 | 30 | 75,240 | 0.15 x 30 h x 2,508 = 4.5 h x 2,508 = **11,286 KZT** | Yerkegali Yergali |
| 7 | R-7 | Synthetic data is unrealistic | Generator parameters are guessed; no clinic data | RQ1 result is questioned; data is regenerated and runs are repeated | 0.30 | 10 | 25,080 | 0.30 x 10 h x 2,508 = 3.0 h x 2,508 = **7,524 KZT** | Aigerim Askarova |
| 8 | R-8 | Supervisor feedback arrives late | Supervisor is busy; one written review per milestone | Decisions wait; rework after late comments | 0.30 | 8 | 20,064 | 0.30 x 8 h x 2,508 = 2.4 h x 2,508 = **6,019 KZT** | Yerkegali Yergali |
| 9 | R-10 | Personal-data requirements | Real data or IIN appears in the repository or demo | Rework of data handling; possible removal of data from the repository | 0.10 | 20 | 50,160 | 0.10 x 20 h x 2,508 = 2.0 h x 2,508 = **5,016 KZT** | Yerkegali Yergali |
| 10 | R-9 | The demo environment fails on the defence day | Docker or network problem on the presentation computer | The live demo is not possible; a recorded demo is used | 0.20 | 6 | 15,048 | 0.20 x 6 h x 2,508 = 1.2 h x 2,508 = **3,010 KZT** | Aigerim Askarova |

**Total expected loss:** 57.7 h = 144,712 KZT. Time reserved in the plan for defects and comments: 3 h per member in sprint 4 and the capacity not used by Must items (see [`07-effort-and-sprint-plan.md`](07-effort-and-sprint-plan.md)).

**Change since the Sketch.** The Sketch ranked schedule, booking protection, ranking as risks 1, 2, 3. The proof of concept (10 of 10 runs with exactly one appointment, no server errors in the final configuration) lowered the probability of R-2 from 0.30 to 0.15, so R-2 has expected cost 4.5 h and now has rank 6. Rank 1 to 3 are R-1, R-4 and R-3.

## C.1 Response plans for the most serious risks

| Risk | Trigger | Action | Owner |
|------|---------|--------|-------|
| R-1 Schedule overrun | At the end of a week the sum of the hours of finished items is below 80% of the plan, or a sprint ends with a Must item not finished | Move Should items out of the sprint at once; drop Could items; if the Must total exceeds the remaining capacity, drop FR-8 and FR-21 and report the change to the supervisor | Aigerim Askarova |
| R-4 Member unavailable | A member reports being unavailable for 3 or more working days | The other member takes only items on the critical path (BL-09, BL-08, BL-26); Should items are dropped; the absent member's items are re-estimated at the next planning | Aigerim Askarova |
| R-3 Ranking does not beat the baseline | RQ1 run on 100 pilot requests shows a mean score not lower than the baseline | Tune weights on a separate set of 100 requests (not the 500 evaluation requests); if still not lower, report the result honestly with the analysis of why; the success criterion is not changed | Yerkegali Yergali |
| R-5 Performance (extra) | Search takes more than 0.8 s on 100 doctors in the pilot measurement | Cache the generated slots in Redis for 60 s and add database indexes; re-measure | Yerkegali Yergali |

Response to R-2 is already part of the design (three levels of protection, ADR-1) and of the tests (TC-NFR-1).
