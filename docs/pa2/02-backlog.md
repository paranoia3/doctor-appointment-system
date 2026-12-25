# B. Product Backlog

PA2, Online Doctor Appointment System. Version 1.0, 21 December 2026. Authors: Yerkegali Yergali, Aigerim Askarova. Supervisor: Zhibek Sarsenova.

Every requirement of component A is covered by at least one item. Items have a priority and an estimate in hours. The order below is the working order (sprint, then dependency). **Items with priority Must form the MVP.**

**Task board:** the items must be created in YouTrack project `DIP` with the identifier in the title (for example `BL-08 FR-3 FR-4 Slot search and ranking`). The file [`backlog-youtrack-import.csv`](backlog-youtrack-import.csv) is ready for import. YouTrack issue numbers (`DIP-N`) are added to the column YouTrack after the import.

| ID | Requirements | Item | Priority | Hours | Owner | Sprint | YouTrack |
|----|--------------|------|----------|-------|-------|--------|----------|
| BL-01 | NFR-7 | Docker Compose (db, redis, backend, worker, frontend) and CI on every pull request | Must | 6 | Yerkegali Yergali | 1 | DIP-? |
| BL-02 | FR-2, FR-3 | Data model: 10 MVP entities, migrations, btree_gist and exclusion constraint | Must | 6 | Yerkegali Yergali | 1 | DIP-? |
| BL-03 | FR-1, NFR-4 | Registration, login, JWT, password hashing | Must | 6 | Yerkegali Yergali | 1 | DIP-? |
| BL-05 | FR-2 | Catalog API: clinics, doctors, specialties, filters | Must | 4 | Yerkegali Yergali | 1 | DIP-? |
| BL-09 | FR-5, FR-6, NFR-1 | Slot hold and booking with row lock and exclusion constraint (from the proof of concept) | Must | 5 | Yerkegali Yergali | 1 | DIP-? |
| BL-10 | FR-7 | Cancellation of an appointment | Must | 3 | Yerkegali Yergali | 1 | DIP-? |
| BL-25 | FR-1 | Frontend scaffold, routing, API client, login and registration screens | Must | 8 | Aigerim Askarova | 1 | DIP-? |
| BL-26 | FR-2, FR-3, FR-5, FR-6 | Screens: specialty choice, top-5 slots, hold timer, booking confirmation | Must | 14 | Aigerim Askarova | 1 | DIP-? |
| BL-34 | — | PA2 package and MTR preparation (each member) | Must | 13 (each) | Both | 1 | DIP-? |
| BL-04 | NFR-5 | Role-based permissions for patient, doctor, administrator | Must | 3 | Yerkegali Yergali | 2 | DIP-? |
| BL-06 | NFR-2, NFR-3 | Synthetic data generator: 5 clinics, 30 doctors, 200 patients; a larger set with 100 doctors for NFR-2 | Must | 6 | Aigerim Askarova | 2 | DIP-? |
| BL-07 | FR-3, FR-16 | Slot generation from schedule templates minus exceptions and appointments | Must | 5 | Yerkegali Yergali | 2 | DIP-? |
| BL-08 | FR-3, FR-4 | Slot search and ranking: top 5, score 0.6 / 0.3 / 0.1 | Must | 8 | Yerkegali Yergali | 2 | DIP-? |
| BL-12 | FR-9, FR-10, FR-13 | Referrals: issue, referral-gated booking, statuses, list | Must | 7 | Yerkegali Yergali | 2 | DIP-? |
| BL-13 | FR-11, FR-12 | Referral expiry job (Celery Beat) and closing after the visit | Must | 4 | Yerkegali Yergali | 2 | DIP-? |
| BL-27 | FR-7, FR-13 | Patient cabinet: appointments, cancellation, referrals and statuses | Must | 9 | Aigerim Askarova | 2 | DIP-? |
| BL-29 | FR-9, FR-12, FR-14 | Doctor screens: day schedule, issue and close referral | Must | 11 | Aigerim Askarova | 2 | DIP-? |
| BL-14 | FR-20 | E-mail reminder 24 h before the visit (Celery) | Must | 4 | Yerkegali Yergali | 3 | DIP-? |
| BL-15 | FR-21 | E-mail notices after booking and cancellation | Should | 3 | Yerkegali Yergali | 3 | DIP-? |
| BL-16 | FR-15, FR-16 | Administration in Django admin: doctors, schedules, vacations | Must | 3 | Yerkegali Yergali | 3 | DIP-? |
| BL-18 | FR-14 | Doctor's schedule API: appointments of one day | Must | 3 | Yerkegali Yergali | 3 | DIP-? |
| BL-19 | NFR-2, NFR-3 | Load tests (Locust) and performance tuning | Must | 7 | Aigerim Askarova | 3 | DIP-? |
| BL-20 | NFR-6 | Backend tests, coverage at least 70% | Must | 5 | Yerkegali Yergali | 3 | DIP-? |
| BL-21 | RQ1 | Evaluation of ranking: 500 requests at 40, 60, 80% occupancy, Wilcoxon test | Must | 5 | Yerkegali Yergali | 3 | DIP-? |
| BL-22 | RQ2, NFR-1 | Evaluation of booking protection: 10 runs of 100 requests, levels switched off one by one | Must | 3 | Aigerim Askarova | 3 | DIP-? |
| BL-28 | FR-8 | Reschedule screen | Should | 3 | Aigerim Askarova | 3 | DIP-? |
| BL-31 | NFR-8 | Usability sessions with 5 participants | Should | 5 | Aigerim Askarova | 3 | DIP-? |
| BL-32 | NFR-8 | End-to-end tests (Playwright) of the booking scenario | Should | 5 | Aigerim Askarova | 3 | DIP-? |
| BL-35 | — | Integration of frontend and backend, bug fixing (each member) | Must | 6 (each) | Both | 3 | DIP-? |
| BL-11 | FR-8 | Atomic rescheduling | Should | 4 | Yerkegali Yergali | 4 | DIP-? |
| BL-23 | NFR-7 | Deployment of the demo and reproducible setup in README | Must | 2 | Yerkegali Yergali | 4 | DIP-? |
| BL-24 | — | Final report, slides, demo (backend part) | Must | 6 | Yerkegali Yergali | 4 | DIP-? |
| BL-33 | — | Final report, slides, demo (frontend part), user guide | Must | 9 | Aigerim Askarova | 4 | DIP-? |
| BL-36 | — | Buffer for defects and supervisor comments (each member) | Must | 3 (each) | Both | 4 | DIP-? |
| BL-17 | FR-17, FR-18, FR-19 | Administrator books and cancels for a patient; clinic appointment list | Could | 6 | Yerkegali Yergali | not planned | DIP-? |
| BL-30 | FR-15, FR-17, FR-18, FR-19 | Administrator screens: booking for a patient, clinic appointment list | Could | 8 | Aigerim Askarova | not planned | DIP-? |

**Totals:** Must 196 h, Should 20 h, Could 14 h. Won't: Telegram bot; Family profiles; Map of clinics and sorting by distance; Waitlist; Live queue; No-show prediction; Patient route (chain of steps); Integration with Damumed and eGov; Payments and telemedicine.

The items of priority Must are the MVP. They cover FR-1 to FR-7, FR-9 to FR-16, FR-20 and NFR-1 to NFR-7, and the evaluation of RQ1 and RQ2.
