# E. Architecture Decision Records

PA2, Online Doctor Appointment System. Version 1.1, 25 December 2026. Authors: Yerkegali Yergali, Aigerim Askarova. Supervisor: Zhibek Sarsenova.

Three records. Requirement identifiers refer to [`01-srs.md`](01-srs.md). The consequences of each record include a cost or a limitation.

## ADR-1. Protection against double booking

**Status:** accepted. The effect of the row lock is measured again with more runs in RQ2 (BL-22).

**Context.** FR-5 requires a hold of 5 minutes, FR-6 and NFR-1 require exactly one appointment when 100 requests book one slot at the same time. FR-6 also requires a clear answer (HTTP 409) for the other patients.

**Options.**
1. PostgreSQL exclusion constraint only.
2. Constraint plus row lock (`SELECT ... FOR UPDATE` on the doctor row).
3. Constraint, row lock and a Redis hold (`SET NX EX 300`) (three levels).
4. Check in application code ("is the slot free?") before the insert, without a database guarantee.

**Decision.** Option 3. The constraint is the final guarantee (NFR-1) and is always on. The Redis hold is required by FR-5 and, in the proof of concept, it kept 99 of 100 contenders away from the database: the 95th-percentile response time of the whole booking flow was 192.3 ms with the hold and 526.6 ms without it (lock and constraint in both). The row lock costs no measurable time (190.4 ms without it against 192.3 ms with it) and protects against deadlocks when requests reach the database without a hold: with the constraint alone 1 of 60 runs ended in deadlocks (99 of 100 requests failed, the longest waited 94 s), with the lock none did. It also serializes later transitions (rescheduling, referral use). Option 4 is rejected because it cannot meet NFR-1 under concurrency.

**Consequences.** Cost: a Redis dependency in the booking path (if Redis is down, booking must fail with HTTP 503 rather than skip the hold) and three mechanisms to test. Limitation: while the hold works, the row lock brings no visible gain, so its benefit is only for the case without a hold. Constraint-only (option 1) also gave exactly one appointment in every run, but it had server errors: 76 of 1000 requests in run 1 (connection limit) and 99 in one run of runs 3 and 6 each (deadlocks), see the [PoC report](06-poc-report.md).

## ADR-2. Free slots are generated on request, not stored

**Status:** accepted.

**Context.** FR-3 and FR-4 need free slots of many doctors for 14 days; FR-16 changes schedules (vacations) after the fact; NFR-2 requires the search within 1 s for 100 doctors.

**Options.**
1. A `slot` table filled in advance for every doctor and day.
2. Slots generated on request from `SCHEDULE_TEMPLATE` minus `SCHEDULE_EXCEPTION` minus active appointments.

**Decision.** Option 2. With 100 doctors, 14 days and about 24 slots per day the search considers about 34,000 candidate slots, which fits in memory; and a vacation (FR-16) takes effect at once, without updating stored rows.

**Consequences.** Limitation: the cost of the search grows with the number of doctors, so NFR-2 is a real risk (R-5); mitigation is a Redis cache of generated slots for 60 s. Cost: ranking and generation code is in the request path and must be covered by tests (TC-FR-3, TC-FR-4, TC-NFR-2).

## ADR-3. Backend framework: Django with Django REST Framework

**Status:** accepted.

**Context.** The team has two members and 120 hours each; FR-15 and FR-16 (administration of doctors, schedules and vacations) must exist without writing screens; NFR-1 needs an exclusion constraint on a time range; NFR-3 requires 95% of requests within 500 ms at 200 users; NFR-6 requires 70% coverage.

**Options.**
1. Django with Django REST Framework.
2. FastAPI with SQLAlchemy and a separate admin interface.

**Decision.** Option 1. The built-in Django admin covers FR-15 and FR-16 at an estimate of 3 h (BL-16) instead of building administrator screens; `django.contrib.postgres` provides `ExclusionConstraint` and `DateTimeRangeField`, which the proof of concept already uses (NFR-1); migrations and the ORM keep the 13-entity model consistent.

**Consequences.** Limitation: published benchmarks report that FastAPI handles more requests per second than Django [12], [13] of the capstone introduction; this is checked by the team's own load test against NFR-3 (BL-19) and, if NFR-3 fails, hot endpoints are tuned (R-5). Cost: the admin interface is generic and is not translated into Kazakh in this course.
