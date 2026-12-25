# G. Effort Estimate and Sprint Plan

PA2, Online Doctor Appointment System. Version 1.0, 21 December 2026. Authors: Yerkegali Yergali, Aigerim Askarova. Supervisor: Zhibek Sarsenova.

## G.1 Available hours (Sketch 6)

| Member | Role | Hours per week | Weeks 3 to 10 |
|--------|------|----------------|---------------|
| Yerkegali Yergali | Backend | 15 | 120 |
| Aigerim Askarova | Frontend | 15 | 120 |
| **Team** | | **30** | **240** |

These figures are the planning assumption of the Project Sketch (15 h per week for each member). **They must be confirmed by the team; if they change, section G.2 changes.**

## G.2 Estimate compared with capacity

| | Hours |
|---|-------|
| Capacity, weeks 3 to 10 | 240 |
| Items with priority Must (MVP) | 196 (82% of capacity) |
| Must plus Should | 216 (90%) |
| Could (not planned) | 14 |

The estimate of the Must items (196 h) is below the capacity (240 h), with a reserve of 44 h. The first draft of the backlog exceeded the capacity of the backend developer; the scope was reduced as follows: the 2-hour reminder is dropped (FR-20 keeps the 24-hour reminder); FR-8 (rescheduling) and FR-21 (e-mail notices) are Should; FR-17, FR-18 and FR-19 (administrator books or cancels for a patient, clinic list) are Could and not planned; the synthetic data generator and the load tests are done by the frontend developer. **This changes Section I.B of the report: administration in the MVP means doctors, schedules and vacations only.**

## G.3 Sprints

### Sprint 1: Weeks 3–5 (21 Dec 2026 – 10 Jan 2027)

**Goal:** Requirements and design done; core running: authentication, data model, booking with three-level protection, search and booking screens; MTR.

| Item | Requirements | Priority | Owner | Hours |
|------|--------------|----------|-------|-------|
| BL-01 Docker Compose (db, redis, backend, worker, frontend) and CI on every pull request | NFR-7 | Must | Yerkegali Yergali | 6 |
| BL-02 Data model: 10 MVP entities, migrations, btree_gist and exclusion constraint | FR-2, FR-3 | Must | Yerkegali Yergali | 6 |
| BL-03 Registration, login, JWT, password hashing | FR-1, NFR-4 | Must | Yerkegali Yergali | 6 |
| BL-05 Catalog API: clinics, doctors, specialties, filters | FR-2 | Must | Yerkegali Yergali | 4 |
| BL-09 Slot hold and booking with row lock and exclusion constraint (from the proof of concept) | FR-5, FR-6, NFR-1 | Must | Yerkegali Yergali | 5 |
| BL-10 Cancellation of an appointment | FR-7 | Must | Yerkegali Yergali | 3 |
| BL-25 Frontend scaffold, routing, API client, login and registration screens | FR-1 | Must | Aigerim Askarova | 8 |
| BL-26 Screens: specialty choice, top-5 slots, hold timer, booking confirmation | FR-2, FR-3, FR-5, FR-6 | Must | Aigerim Askarova | 14 |
| BL-34 PA2 package and MTR preparation (each member) | — | Must | Both | 13 (each) |

| Member | Capacity | Planned (Must) | Planned (all) | Load |
|--------|----------|----------------|---------------|------|
| Yerkegali Yergali | 45 h | 43 h | 43 h | 96% |
| Aigerim Askarova | 45 h | 35 h | 35 h | 78% |

### Sprint 2: Weeks 6–7 (11 Jan – 24 Jan 2027)

**Goal:** Search and ranking, referrals, roles, patient cabinet, doctor screens, synthetic data.

| Item | Requirements | Priority | Owner | Hours |
|------|--------------|----------|-------|-------|
| BL-04 Role-based permissions for patient, doctor, administrator | NFR-5 | Must | Yerkegali Yergali | 3 |
| BL-06 Synthetic data generator: 5 clinics, 30 doctors, 200 patients; a larger set with 100 doctors for NFR-2 | NFR-2, NFR-3 | Must | Aigerim Askarova | 6 |
| BL-07 Slot generation from schedule templates minus exceptions and appointments | FR-3, FR-16 | Must | Yerkegali Yergali | 5 |
| BL-08 Slot search and ranking: top 5, score 0.6 / 0.3 / 0.1 | FR-3, FR-4 | Must | Yerkegali Yergali | 8 |
| BL-12 Referrals: issue, referral-gated booking, statuses, list | FR-9, FR-10, FR-13 | Must | Yerkegali Yergali | 7 |
| BL-13 Referral expiry job (Celery Beat) and closing after the visit | FR-11, FR-12 | Must | Yerkegali Yergali | 4 |
| BL-27 Patient cabinet: appointments, cancellation, referrals and statuses | FR-7, FR-13 | Must | Aigerim Askarova | 9 |
| BL-29 Doctor screens: day schedule, issue and close referral | FR-9, FR-12, FR-14 | Must | Aigerim Askarova | 11 |

| Member | Capacity | Planned (Must) | Planned (all) | Load |
|--------|----------|----------------|---------------|------|
| Yerkegali Yergali | 30 h | 27 h | 27 h | 90% |
| Aigerim Askarova | 30 h | 26 h | 26 h | 87% |

### Sprint 3: Weeks 8–9 (25 Jan – 7 Feb 2027)

**Goal:** Reminders, referral expiry, administration, integration, tests, load tests and evaluation of RQ1 and RQ2.

| Item | Requirements | Priority | Owner | Hours |
|------|--------------|----------|-------|-------|
| BL-14 E-mail reminder 24 h before the visit (Celery) | FR-20 | Must | Yerkegali Yergali | 4 |
| BL-15 E-mail notices after booking and cancellation | FR-21 | Should | Yerkegali Yergali | 3 |
| BL-16 Administration in Django admin: doctors, schedules, vacations | FR-15, FR-16 | Must | Yerkegali Yergali | 3 |
| BL-18 Doctor's schedule API: appointments of one day | FR-14 | Must | Yerkegali Yergali | 3 |
| BL-19 Load tests (Locust) and performance tuning | NFR-2, NFR-3 | Must | Aigerim Askarova | 7 |
| BL-20 Backend tests, coverage at least 70% | NFR-6 | Must | Yerkegali Yergali | 5 |
| BL-21 Evaluation of ranking: 500 requests at 40, 60, 80% occupancy, Wilcoxon test | RQ1 | Must | Yerkegali Yergali | 5 |
| BL-22 Evaluation of booking protection: 10 runs of 100 requests, levels switched off one by one | RQ2, NFR-1 | Must | Aigerim Askarova | 3 |
| BL-28 Reschedule screen | FR-8 | Should | Aigerim Askarova | 3 |
| BL-31 Usability sessions with 5 participants | NFR-8 | Should | Aigerim Askarova | 5 |
| BL-32 End-to-end tests (Playwright) of the booking scenario | NFR-8 | Should | Aigerim Askarova | 5 |
| BL-35 Integration of frontend and backend, bug fixing (each member) | — | Must | Both | 6 (each) |

| Member | Capacity | Planned (Must) | Planned (all) | Load |
|--------|----------|----------------|---------------|------|
| Yerkegali Yergali | 30 h | 26 h | 29 h | 97% |
| Aigerim Askarova | 30 h | 16 h | 29 h | 97% |

### Sprint 4: Week 10 (8 Feb – 14 Feb 2027)

**Goal:** Deployment, final documentation, presentation and defence.

| Item | Requirements | Priority | Owner | Hours |
|------|--------------|----------|-------|-------|
| BL-11 Atomic rescheduling | FR-8 | Should | Yerkegali Yergali | 4 |
| BL-23 Deployment of the demo and reproducible setup in README | NFR-7 | Must | Yerkegali Yergali | 2 |
| BL-24 Final report, slides, demo (backend part) | — | Must | Yerkegali Yergali | 6 |
| BL-33 Final report, slides, demo (frontend part), user guide | — | Must | Aigerim Askarova | 9 |
| BL-36 Buffer for defects and supervisor comments (each member) | — | Must | Both | 3 (each) |

| Member | Capacity | Planned (Must) | Planned (all) | Load |
|--------|----------|----------------|---------------|------|
| Yerkegali Yergali | 15 h | 11 h | 15 h | 100% |
| Aigerim Askarova | 15 h | 12 h | 12 h | 80% |

## G.4 Milestones

| Milestone | Date | Evidence |
|-----------|------|----------|
| PA2 design review | In the PA2 session (date per course schedule) | This package, `docs/pa2` |
| MTR | Sunday 10 January 2027 (end of week 5; check the course calendar) | Sprint 1 done: authentication, data model, booking with three-level protection, search and booking screens |
| PA3 and PA4 | Weeks 6 to 8 (11 to 31 January 2027) | Tests, load tests and the evaluation of RQ1 and RQ2 (BL-19 to BL-22) |
| ETR | Weeks 9 to 10 | Final report, deployment, slides |
| Final defence | Week 10, 8 to 14 February 2027 | Demo, report, repository tag |
