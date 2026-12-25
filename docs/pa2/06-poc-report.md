# F. Proof of Concept Report: booking protection

PA2, Online Doctor Appointment System. Version 1.1, 25 December 2026. Authors: Yerkegali Yergali, Aigerim Askarova. Supervisor: Zhibek Sarsenova.

## F.1 Technical question

Sketch 4: can the booking service guarantee exactly one appointment when 100 requests book one slot at the same time, using a Redis hold, a row lock and a PostgreSQL exclusion constraint, and what does each level add to the response time? (Risk R-2; requirements FR-5, FR-6, NFR-1; RQ2.)

## F.2 Pass condition (from Sketch 4)

In every run the database holds exactly one appointment for the slot; 99 requests receive HTTP 409; no server error (5xx); no hold remains after its 5 minutes. Fail: any run with zero or two or more appointments, or any 5xx.

## F.3 What was built

Source code is in `src/backend` (Django 6, Django REST Framework, PostgreSQL 16, Redis). Components have the names of the architecture: Django apps `catalog` (model `Doctor`) and `booking` (model `Appointment` with `ExclusionConstraint`, service `booking/services.py`, endpoints `POST /api/v1/slots/hold` and `POST /api/v1/appointments`). Protection levels are switched by the environment variables `BOOKING_HOLD` and `BOOKING_LOCK`; the constraint is always on. There is no authentication in the proof of concept (the patient is a number in the request).

Run instructions are in `src/backend/README.md`.

## F.4 Automated tests

`python -m pytest` in `src/backend`: **19 tests, all passed**, 10 repetitions in a row without a failure. Line coverage of the `booking` and `catalog` packages: 100% (`pytest --cov=booking --cov=catalog`). The tests check: hold and confirm creates one appointment; a second patient cannot hold a held slot; a booked slot cannot be held; confirm without a valid hold is rejected; a failed confirmation releases the hold and never removes the hold of another patient; the database rejects an overlapping appointment; a cancelled slot can be booked again; hold time to live is 300 s; a failure of PostgreSQL or Redis gives HTTP 503; invalid input gives HTTP 400 and an unknown doctor HTTP 404; **100 simultaneous requests give exactly one appointment (HTTP 201 once, HTTP 409 99 times, no 5xx, no hold left) in the three configurations with a hold or a row lock**. The constraint alone is tested with 20 requests, where a deadlock (HTTP 503) is allowed but a double booking is not.

Version 1.0 had 10 tests. On the second computer they failed in 7 of 10 repetitions, because 100 test threads and the test runner need more than the 100 connections that PostgreSQL allows by default. `docker-compose.poc.yml` now sets the limit to 200.

## F.5 Experiment E2: 100 simultaneous requests over HTTP, 10 runs

`src/backend/experiments/e2_concurrency.py` starts gunicorn (4 processes, 20 threads each), releases 100 client threads at once with a barrier, and repeats 10 times for each configuration (1,000 requests per configuration). Raw output: `docs/pa2/poc-results/`. Environment: one Linux container, PostgreSQL 16 and Redis on the same machine, so absolute times are only indicative.

**Run 2 (computer 1, 80 server threads):**

| Configuration | Runs with exactly one appointment | HTTP 201 | HTTP 409 | HTTP 5xx | p95 of one request, ms | Median, ms |
|---|---|---|---|---|---|---|
| full (hold + lock + constraint) | 10/10 | 10 | 990 | 0 | 192.3 | 102.7 |
| no hold (lock + constraint) | 10/10 | 10 | 990 | 0 | 526.6 | 311.3 |
| no lock (hold + constraint) | 10/10 | 10 | 990 | 0 | 190.4 | 89.2 |
| constraint only (baseline) | 10/10 | 10 | 990 | 0 | 470.7 | 228.6 |

p95 added by the hold and the lock over the constraint alone: **-278.4 ms** (negative: the full protection was faster than the constraint alone in this setup).

**Run 1 (computer 1, 120 server threads, more than the 100 connections PostgreSQL allows by default):**

| Configuration | Runs with exactly one appointment | HTTP 201 | HTTP 409 | HTTP 5xx | p95 of one request, ms | Median, ms |
|---|---|---|---|---|---|---|
| full (hold + lock + constraint) | 10/10 | 10 | 990 | 0 | 221.8 | 99.8 |
| no hold (lock + constraint) | 10/10 | 10 | 875 | 115 | 737.9 | 392.9 |
| no lock (hold + constraint) | 10/10 | 10 | 990 | 0 | 259.7 | 99.7 |
| constraint only (baseline) | 10/10 | 10 | 914 | 76 | 591.3 | 275.9 |

The 5xx answers of the first run are `FATAL: too many clients already` in the PostgreSQL log: when no hold is used, all 100 requests reach the database at once. The booking result was still correct (one appointment in every run).

**Runs 3 to 6 (computer 2: Windows 11, Docker Desktop, Intel Core i5-12500H, PostgreSQL 16.16, 80 server threads).** Run 3 used the code of version 1.0, runs 4 to 6 the corrected code (F.7). Every run of every configuration ended with exactly one appointment. The cells show p95 in ms.

| Configuration | Run 3, 10 runs | Run 4, 10 runs | Run 5, 10 runs | Run 6, 60 runs | HTTP 5xx |
|---|---|---|---|---|---|
| full (hold + lock + constraint) | 205.1 | 207.2 | 216.4 | 121.1 | 0 |
| no hold (lock + constraint) | 336.8 | 298.6 | 316.0 | 203.9 | 0 |
| no lock (hold + constraint) | 211.1 | 206.5 | 190.0 | not measured | 0 |
| constraint only (baseline) | 47,167.2 | 276.3 | 380.5 | 149.0 | 99 in run 3, 99 in run 6 |

**Deadlocks with the constraint alone.** All 198 errors of the baseline are `deadlock detected` in the PostgreSQL log: simultaneous INSERTs wait for each other while they check the exclusion constraint, and PostgreSQL resolves one deadlock per second (`deadlock_timeout`). This is rare but severe: in run 6 it happened in 1 of 60 runs, and in that run 99 of 100 requests failed and the longest waited 94 s. The p95 of run 6 does not show it, because the failed requests are fewer than 5% of all. A deadlock never occurred in a configuration with the row lock or the hold.

## F.6 Result

- **Pass for the chosen design (hold + lock + constraint).** In all six experiments every run gave exactly one appointment, 99 of 100 requests received HTTP 409 and there were no server errors. The configurations without a hold failed the condition 'no 5xx' in run 1, and the constraint alone also in runs 3 and 6.
- The constraint alone is sufficient against double booking, but not for a stable service: it can deadlock.
- The hold removes load from the database: p95 with lock and constraint falls from 526.6 to 192.3 ms on computer 1 and from 298.6 to 207.2 ms on computer 2 (run 4).
- The row lock does not change the time when the hold works (190.4 against 192.3 ms). Its use is different: when requests reach the database without a hold, it puts them in a queue and no deadlock was seen (0 in 90 runs on computer 2, runs 3 to 6).
- **Correction of version 1.0.** Version 1.0 said that no hold remained after a run. A check on computer 2 found one hold left after each of 5 runs: a late request could hold a slot that was already booked, and the hold stayed until its 5 minutes ended. This is corrected; in runs 4 to 6 no hold remained.

**Limits.** Two computers, client and server on the same machine; absolute times are only indicative. The frequency of deadlocks (1 in 60) is a rough estimate.

**Differences from the plan of Sketch 4:** the load was generated with a barrier-synchronised Python client over HTTP, not with Locust (Locust is used for NFR-2 and NFR-3 in BL-19); the proof of concept has no authentication; the database was on the same machine.

## F.7 Effect on the design

Done in version 1.1:

1. A booked slot cannot be held, and a failed confirmation releases its own hold. In the sequence diagram (D.4) this adds one check in PostgreSQL after `SET NX EX 300`.
2. A failure of PostgreSQL or Redis, a deadlock included, returns HTTP 503, not 500.
3. Tests and the experiment start in Docker with one command, with a connection limit of 200.

Decisions:

4. Keep three levels (ADR-1). The row lock stays as protection against deadlocks for the case when the hold does not work; RQ2 (BL-22) measures this with more runs.
5. The total of server threads must stay below the PostgreSQL connection limit, or a connection pooler is added (BL-01).
6. The risk R-2 probability is lowered from 0.30 to 0.15 ([`03-risk-register.md`](03-risk-register.md)).
