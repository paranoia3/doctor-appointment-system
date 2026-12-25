# Project Charter

Capstone Project (CP 2026), Week 1. Version 1.0, 7 December 2026.

| | |
|---|---|
| **Project title** | Development of an online doctor appointment system with electronic referrals and selection of the nearest free time |
| **Project type** | Application project with two comparative experiments, team of 2 students |
| **Team** | Yerkegali Yergali — backend developer; Aigerim Askarova — frontend developer |
| **Graduation project supervisor** | Сарсенова Жибек Нуржановна (Sarsenova Zhibek Nurzhanovna) |
| **Repository** | https://github.com/paranoia3/doctor-appointment-system |
| **Task board** | YouTrack, project DIP: https://yerkegali.youtrack.cloud/projects/DIP/issues?sort=id |

---

## 1. Problem statement

Online booking of outpatient appointments exists in Kazakhstan (Damumed, the eGov service "Appointment with a doctor", DOQ.kz, MedElement), but it is organized around one doctor in one clinic. Our hands-on tests of five systems (23.10.2026) and interviews with 3 medical workers and 3 patients show three problems:

1. **Finding a free slot is manual.** To find the earliest convenient appointment for a specialty, a patient checks doctors and clinics one by one. No tested system ranks free slots across doctors and clinics by waiting time and distance together.
2. **Referrals are not connected to booking.** A patient books each step after a referral separately; referrals expire (30 days) while patients wait for a specialist.
3. **Missed appointments are not handled.** Freed slots are lost; a specialist reported 2–4 no-shows out of 15 patients per day.

The project builds a web system in which a patient books an appointment in 1–2 minutes: the system recommends the best free slots across doctors and clinics, prevents double booking, and lets electronic referrals control booking with specialists.

## 2. Stakeholders

| Stakeholder | Interest | Role in the project |
|---|---|---|
| Patients (adults, booking for themselves or family) | Get a suitable appointment quickly, understand what to do with a referral | Primary users; interview and usability-session participants |
| Doctors | See the day's schedule and patient history, issue referrals the patient can act on | Users; interview participants |
| Clinic administrators and registry staff | Manage doctors, rooms and schedules; fewer lost slots | Users; interview participants |
| Graduation project supervisor | A project that meets the diploma requirements | Reviews deliverables and scope decisions |
| Course instructor | Course milestones met with evidence | Assesses PA1–PA4, MTR, ETR |
| Project team | Working product, passed course and defence | Develops, tests, documents |

## 3. Objectives

| # | Objective | Measured by |
|---|---|---|
| O1 | Implement the MVP of the booking system as a client–server web application | MVP requirements below pass their acceptance tests |
| O2 | Implement nearest-slot recommendation across doctors and clinics | Experiment E1 against the "earliest free slot" baseline (RQ1) |
| O3 | Guarantee that one slot cannot be booked twice under concurrent requests | Experiment E2: 100 simultaneous requests for one slot (RQ2) |
| O4 | Implement electronic referrals that control booking with narrow specialists | Automated tests: bookings without an active referral are rejected |
| O5 | Deliver a reproducible, tested and documented product | One-command start with Docker Compose; CI on every pull request; final report |

## 4. Scope

### In scope for this course (MVP)

| ID | Feature |
|---|---|
| F1 | Registration and login by IIN or phone, JWT tokens |
| F3 | Catalog of clinics and doctors with filters |
| F4 | Nearest free slot search by specialty across all doctors (top-5 ranking) |
| F5 | Booking, cancellation and rescheduling, with a temporary slot hold |
| F8–F10 | Referrals issued by a doctor; narrow specialists bookable only with an active referral; statuses and automatic expiry |
| F12 | Doctor's schedule for a day and a week, patient card with visit history |
| F15 | Email reminders 24 h and 2 h before the appointment |
| F17 | Administration of doctors, rooms and schedules (Django admin) |

### Out of scope for this course

- v1 and v2 features of the graduation project (family profiles, map, waitlist, live queue, analytics dashboard, patient route, Telegram bot, no-show prediction, QR check-in). They are developed after the course if time permits.
- Payments, insurance, telemedicine, electronic health records.
- Integration with real national systems (Damumed, eGov).

### Constraints and assumptions

- 150 hours per student (300 hours for the team) over 10 weeks.
- Only synthetic data: 5 clinics, 30 doctors, 200 patients; no real personal data in the repository.
- Stack: Django + Django REST Framework, PostgreSQL, Redis, Celery; React + TypeScript; Docker Compose; GitHub Actions.

## 5. Success criteria

| # | Criterion | Target |
|---|---|---|
| SC1 | MVP functionality | All acceptance criteria of F1, F3–F5, F8–F10, F12, F15, F17 pass in automated tests |
| SC2 | Slot recommendation (E1, RQ1) | Lower mean combined score than the "earliest free slot" baseline on 500 synthetic requests; mean waiting time not more than 10 % worse; paired Wilcoxon test, α = 0.05 |
| SC3 | No double booking (E2, RQ2) | Exactly 1 appointment in each of 10 runs of 100 simultaneous requests for one slot |
| SC4 | Performance (E3) | Nearest-slot search ≤ 1 s for 100 doctors and a 14-day horizon; 95 % of API requests ≤ 500 ms at 200 concurrent users |
| SC5 | Code quality | Backend test coverage ≥ 70 %; CI runs tests on every pull request |
| SC6 | Reproducibility | The whole system starts with one `docker compose up` command following the README |
| SC7 | Security | No secrets in the repository; role-based access checked by tests; relevant OWASP Top 10 risks reviewed |

## 6. Milestones

| Course week | Milestone | Deliverable |
|---|---|---|
| 1 | Charter, topic, related work, research questions | This charter; [`week1-related-work.md`](week1-related-work.md) |
| 2 | Problem definition and related work | PA1 |
| 3–4 | Requirements, risks, architecture, plan; environment, data model, authentication | PA2 |
| 5 | Core prototype: search → slot ranking → booking with hold | MTR |
| 6 | Integrated MVP, CI pipeline | PA3 |
| 7–8 | Testing, experiments E1–E3, evaluation | PA4 |
| 9 | Documentation, deployment, reproducibility | Release |
| 10 | Complete project package | ETR |

## 7. Responsibilities

| Member | Responsibilities |
|---|---|
| Yerkegali Yergali | Data model, REST API, slot generation and ranking, booking and double-booking protection, referrals, reminders (Celery), experiments E1–E3, backend tests |
| Aigerim Askarova | Patient, doctor and administrator interfaces, search and booking screens, referral screens, API integration, frontend and E2E tests |
| Both | API contract (Swagger), synthetic data, code review of each other's pull requests, demo scenarios, report |

## 8. Prior-work snapshot

State of the project at the start of the course, fixed by the Git tag `prob-period-1` (commit `7a9e139`):

- **Done before the course:** proposal, interviews (3 medical workers, 3 patients), literature review (21 sources), comparison of 5 existing systems, technology comparison, requirements, architecture diagrams, clickable HTML prototype, evaluation plan, risk register. The supervisor's review of 24.10.2026 recommended "excellent".
- **Not started:** implementation. `src/backend`, `src/frontend` (except the prototype), `src/ml` and `tests` contain only README files.

Only work done after this snapshot is presented as course work.

## 9. Main risks

| Risk | Response | Owner |
|---|---|---|
| Implementation starts late against the original plan (milestones M2–M3 were not reached) | Course MVP limited to the features in section 4; weekly board review | Both |
| Concurrency bugs cause double booking | Three protection levels; E2 in CI before MTR and ETR | Yerkegali |
| One team member is unavailable | Shared Swagger contract; API mocks on the frontend | Both |
| Performance targets are not met | Early load test before MTR; caching of generated slots | Yerkegali |

## 10. AI Use Statement

Claude (Anthropic) was used to draft this charter from the team's existing project documents (`docs/01-proposal.md`, `docs/09-evaluation-plan.md`, `docs/10-management.md`). The team reviewed and edited the text and is responsible for its content. Key prompts are kept in `docs/ai-log.md`.

## 11. Approval

| Name | Role | Date | Signature |
|---|---|---|---|
| Yerkegali Yergali | Team member | | |
| Aigerim Askarova | Team member | | |
| Sarsenova Zhibek Nurzhanovna | Supervisor | | |
