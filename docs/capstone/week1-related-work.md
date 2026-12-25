# Capstone Project, Week 1: Topic, Related Work and Research Questions

Team: Yerkegali Yergali (backend), Aigerim Askarova (frontend).
Draft, 7 December 2026.

## 1. Preliminary topic

Confirmed graduation topic: **Development of an online doctor appointment system with electronic referrals and selection of the nearest free time.**

Focus for the Capstone course (MVP within 150 hours): nearest-slot recommendation across doctors and clinics, booking without double booking, and referral-gated booking with specialists.

## 2. Comparison of sources with our project

10 sources: 8 scientific publications (rows 1–8) and 2 existing solutions used in Kazakhstan (rows 9–10).

| No. | Source (authors, year) | What it does | Method or technology | Limitation | How our project differs |
|---|---|---|---|---|---|
| 1 | Ala, Chen, 2022. "Appointment scheduling problem in complexity systems of the healthcare services: a comprehensive review." *Journal of Healthcare Engineering*. doi:10.1155/2022/5819813 | Reviews appointment scheduling research and groups it by patient flow, patient preferences and random arrival and service times | Literature review of more than 150 papers | Covers models for clinic operations, not patient-facing booking services | Builds a patient-facing service that uses patient preferences (time of day, distance) directly in slot ranking |
| 2 | Yan, Huang, Kuo, Tang, 2022. "Dynamic appointment scheduling for outpatient clinics with multiple physicians and patient choice." *Journal of Management Science and Engineering*. doi:10.1016/j.jmse.2021.02.002 | Schedules appointments online for several physicians when patients can reject an unwanted slot or accept it with a higher no-show risk | Stochastic overbooking model, myopic scheduling policy, computational experiments | Optimizes clinic profit; evaluated only in computational experiments | Optimizes patient-side metrics (waiting time, distance) and offers a ranked top-5 of slots instead of one slot; compared with an "earliest slot" baseline |
| 3 | Salazar, Parreira, Fernandes, Leithardt, 2022. "No-show in medical appointments with machine learning techniques: a systematic literature review." *Information*. doi:10.3390/info13110507 | Reviews machine learning techniques for no-show prediction and the factors linked to no-shows; the most significant determinants are the patient's age, a previously missed appointment and the time between booking and the appointment (lead time) | Systematic literature review (PRISMA), 24 articles | Results depend on the dataset and setting of each study; prediction is not connected to how slots are offered | Uses the determinants in the design: waiting time until the appointment is a criterion of slot ranking, and every booking gets reminders |
| 4 | Oikonomidi, Norman, McGarrigle, Stokes, van der Veer, Dowding, 2023. "Predictive model-based interventions to reduce outpatient no-shows: a rapid systematic review." *Journal of the American Medical Informatics Association*. doi:10.1093/jamia/ocac242 | Reviews interventions that act on predicted no-show risk; model-targeted text and phone reminders reduce no-shows | Rapid systematic review of 7 RCTs and 1 non-RCT | Does not compare targeted reminders with reminders sent to everyone; little on cost | Sends reminders to all patients in the MVP; targeted extra reminders for high-risk patients are planned for v2 and compared with reminding everyone |
| 5 | Azamar-Alonso, Costa, Huebner, Tarride, 2019. "Electronic referral systems in health care: a scoping review." *ClinicoEconomics and Outcomes Research*. doi:10.2147/CEOR.S195597 | Reviews the effectiveness and cost-effectiveness of electronic referral systems | Scoping review (9 of 274 publications included) | Evidence is positive but limited; one full economic evaluation; English-language studies from other countries | Ties an electronic referral directly to booking: a narrow specialist can be booked only with an active referral, and the referral closes after the visit |
| 6 | Naimer et al., 2022. "Specialist wait time reporting using family physicians' electronic medical record data: a mixed method study of feasibility and clinical utility." *BMC Primary Care*. doi:10.1186/s12875-022-01679-x | Measures wait time from primary care referral to specialist visit from medical records | Mixed-methods study, 7141 referrals | Two practices in Canada; wait times are reported to physicians, not used for booking | Shows waiting time to patients when they choose a slot and measures days from referral to visit |
| 7 | Yermukhanova, Buribayeva, Abdikadirova, Tursynbekova, Kurganbekova, 2022. "SWOT analysis and expert assessment of the effectiveness of the introduction of healthcare information systems in polyclinics in Aktobe, Kazakhstan." *Journal of Preventive Medicine and Public Health*. doi:10.3961/jpmph.22.360 | Assesses health information systems in polyclinics in Aktobe, Kazakhstan | Expert assessment (40 experts) and SWOT analysis | One region; expert opinions only; the main gains are administrative, not for patients | Targets patient-side benefits in Kazakhstan (time to find a slot, referral handling) and measures them |
| 8 | Ports, Grittner, 2012. "Serializable snapshot isolation in PostgreSQL." *Proceedings of the VLDB Endowment*. doi:10.14778/2367502.2367523 | Describes serializable snapshot isolation in PostgreSQL and its performance | Database implementation and benchmarks | General database workloads, not booking of time slots | Applies PostgreSQL features (row locking and an exclusion constraint) to the booking problem and tests them under 100 concurrent requests for one slot |
| 9 | Damumed, patient app (state medical information system, Kazakhstan). https://damumed.kz (accessed 23.10.2026) | Lets a patient book with the district doctor of the clinic of attachment and see free times | Hands-on test with a patient account, screenshots | Only the own clinic and district doctor; no recommendation across doctors and clinics; link between referrals and booking not confirmed | Recommends slots across doctors and clinics and connects referrals to booking |
| 10 | DOQ.kz (private booking service, Kazakhstan). https://doq.kz (accessed 23.10.2026) | Shows doctors by specialty with free times, filters "today" and "nearby", and a map | Hands-on test as a guest, screenshots | Results are not ranked by waiting time and distance together; no referrals (private paid visits) | Ranks slots by a weighted score of waiting time, distance and time of day, and supports referrals |

## 3. Research questions

**RQ1 (comparative).** Does ranking free slots across doctors and clinics by a weighted score of waiting time, travel distance and time-of-day preference give patients appointments with a lower mean waiting time and travel distance than the earliest-available-slot baseline, on a synthetic dataset of 5 clinics, 30 doctors and 200 patients?

- Comes from: sources 1–2 (patient preferences are studied from the clinic side, in computational experiments), 3 (long lead time is one of the main determinants of no-shows) and 9–10 (existing services do not rank slots across doctors and clinics).
- Measured: mean waiting time, mean distance (km), combined score, search response time.
- Compared against: the earliest-available-slot baseline on the same data.

**RQ2 (comparative).** When 100 requests try to book the same slot at the same time, does combining a Redis slot hold, row-level locking and a PostgreSQL exclusion constraint result in exactly one booking, and how much does it add to the 95th-percentile response time compared with the exclusion constraint alone?

- Comes from: source 8 (PostgreSQL concurrency is evaluated on general workloads, not on slot booking).
- Measured: number of successful bookings, error rate, 95th-percentile response time (load test with Locust).
- Compared against: the exclusion constraint alone.

## 4. References

1. A. Ala and F. Chen, "Appointment scheduling problem in complexity systems of the healthcare services: a comprehensive review," *Journal of Healthcare Engineering*, vol. 2022, pp. 1–16, 2022. doi:10.1155/2022/5819813. Full text: https://pmc.ncbi.nlm.nih.gov/articles/PMC8913063/
2. C. Yan, G. Q. Huang, Y.-H. Kuo, and J. Tang, "Dynamic appointment scheduling for outpatient clinics with multiple physicians and patient choice," *Journal of Management Science and Engineering*, vol. 7, no. 1, pp. 19–35, 2022. doi:10.1016/j.jmse.2021.02.002. Full text: https://www.sciencedirect.com/science/article/pii/S2096232021000044
3. L. H. A. Salazar, W. D. Parreira, A. M. R. Fernandes, and V. R. Q. Leithardt, "No-show in medical appointments with machine learning techniques: a systematic literature review," *Information*, vol. 13, no. 11, art. 507, 2022. doi:10.3390/info13110507. Full text: https://www.mdpi.com/2078-2489/13/11/507
4. T. Oikonomidi, G. Norman, L. McGarrigle, J. Stokes, S. N. van der Veer, and D. Dowding, "Predictive model-based interventions to reduce outpatient no-shows: a rapid systematic review," *Journal of the American Medical Informatics Association*, vol. 30, no. 3, pp. 559–569, 2023. doi:10.1093/jamia/ocac242. Full text: https://pmc.ncbi.nlm.nih.gov/articles/PMC9933067/
5. A. Azamar-Alonso, A. P. Costa, L.-A. Huebner, and J.-E. Tarride, "Electronic referral systems in health care: a scoping review," *ClinicoEconomics and Outcomes Research*, vol. 11, pp. 325–333, 2019. doi:10.2147/CEOR.S195597. Full text: https://pmc.ncbi.nlm.nih.gov/articles/PMC6511625/
6. M. S. Naimer, B. Aliarzadeh, C. M. Bell, N. Ivers, L. Jaakkimainen, W. McIsaac, C. Meaney, R. Moineddin, J. A. Permaul, T. Makuwaza, and S. Kukan, "Specialist wait time reporting using family physicians' electronic medical record data: a mixed method study of feasibility and clinical utility," *BMC Primary Care*, vol. 23, art. 72, 2022. doi:10.1186/s12875-022-01679-x. Full text: https://pmc.ncbi.nlm.nih.gov/articles/PMC8988329/
7. L. Yermukhanova, Z. Buribayeva, I. Abdikadirova, A. Tursynbekova, and M. Kurganbekova, "SWOT analysis and expert assessment of the effectiveness of the introduction of healthcare information systems in polyclinics in Aktobe, Kazakhstan," *Journal of Preventive Medicine and Public Health*, vol. 55, no. 6, pp. 539–548, 2022. doi:10.3961/jpmph.22.360. Full text: https://pmc.ncbi.nlm.nih.gov/articles/PMC9742405/
8. D. R. K. Ports and K. Grittner, "Serializable snapshot isolation in PostgreSQL," *Proceedings of the VLDB Endowment*, vol. 5, no. 12, pp. 1850–1861, 2012. doi:10.14778/2367502.2367523. Full text: https://arxiv.org/abs/1208.4179
9. Damumed, patient application of the state medical information system of Kazakhstan. https://damumed.kz (accessed 23 October 2026). Hands-on test screenshots: docs/screenshots/existing-systems/ in the project repository.
10. DOQ.kz, online doctor booking service. https://doq.kz (accessed 23 October 2026). Hands-on test screenshots: docs/screenshots/existing-systems/ in the project repository.

## 5. Prior work and AI use

- **Prior work.** The literature review, existing-system comparison and requirements were prepared for the first pre-defense before this course. Their state is fixed by the tag `prob-period-1` in the repository.
- **AI Use Statement.** Claude (Anthropic) was used to draft this comparison table and the wording of the research questions from the team's existing literature review, and to check every DOI against Crossref and the abstracts. The team checked every source and is responsible for the content.
