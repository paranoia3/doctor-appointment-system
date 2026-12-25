# A. Software Requirements Specification (SRS)

PA2, Online Doctor Appointment System. Version 1.0, 21 December 2026. Authors: Yerkegali Yergali, Aigerim Askarova. Supervisor: Zhibek Sarsenova.

**Priorities:** Must = MVP, Should = planned if capacity remains, Could = not planned, Won't = outside this course. **Users:** patient, doctor, clinic administrator, e-mail service (external). **Scope:** see 'Won't' list at the end.

## A.1 Functional requirements

| ID | Requirement | Type | Priority | Acceptance criterion | Test ID |
|----|-------------|------|----------|----------------------|---------|
| FR-1 | The system shall let a person register and log in with a 12-digit IIN or a phone number and a password. | Functional | Must | Registration with a valid IIN or a phone in the format +7XXXXXXXXXX creates an account; a second registration with the same IIN or phone is rejected with HTTP 409; an IIN that is not 12 digits or fails the control-digit check is rejected with HTTP 400; login returns an access token valid for 15 minutes and a refresh token valid for 7 days. | TC-FR-1 |
| FR-2 | The system shall show a catalog of clinics and doctors that can be filtered by specialty, clinic and consultation language. | Functional | Must | A request with filters returns only doctors that match all selected filters; a request with no match returns HTTP 200 with an empty list. | TC-FR-2 |
| FR-3 | The system shall return the five best free slots across doctors and clinics for a chosen specialty within the next 14 days. | Functional | Must | For a given specialty the response contains at most 5 slots with start time within 14 days; no returned slot overlaps an existing appointment, a doctor's break or a vacation. | TC-FR-3 |
| FR-4 | The system shall order the returned slots by score = 0.6 x waiting time + 0.3 x distance + 0.1 x time-of-day penalty, each term normalized to the range 0 to 1. | Functional | Must | Slots in the response are in ascending order of score; for every slot the score recomputed by the test from the same inputs differs from the returned score by less than 0.000001. | TC-FR-4 |
| FR-5 | The system shall hold a chosen slot for 5 minutes while the patient confirms the booking. | Functional | Must | After a hold is created, a hold request for the same slot by another patient returns HTTP 409; the hold key expires within 300 s (time to live between 295 s and 300 s right after creation). | TC-FR-5 |
| FR-6 | The system shall create exactly one appointment when several patients confirm the same slot at the same time. | Functional | Must | When 100 requests book one slot simultaneously, the database holds exactly 1 appointment with status booked, 1 request returns HTTP 201 and 99 return HTTP 409; a confirmation without a valid hold returns HTTP 409. | TC-FR-6 |
| FR-7 | The system shall let a patient cancel an own appointment. | Functional | Must | After cancellation the appointment has status cancelled and the same slot can be booked again; cancelling another patient's appointment returns HTTP 403. | TC-FR-7 |
| FR-8 | The system shall let a patient reschedule an appointment to another slot. | Functional | Should | The new appointment is created and the old one is cancelled in one transaction; if the new slot is taken, the old appointment stays booked and the response is HTTP 409. | TC-FR-8 |
| FR-9 | The system shall let a doctor issue an electronic referral to a specialist. | Functional | Must | A referral can be issued only for a patient who has an appointment with this doctor (otherwise HTTP 403); it contains the target specialty and a validity period of 30 days; the patient's list of referrals contains it in the next request. | TC-FR-9 |
| FR-10 | The system shall allow booking with a specialty marked as referral-required only with an active referral. | Functional | Must | Booking such a specialty without an active referral returns HTTP 403 with an explanation; booking with an active referral succeeds and sets the referral status to used; the same referral cannot be used for a second appointment. | TC-FR-10 |
| FR-11 | The system shall expire a referral automatically when its validity period ends. | Functional | Must | A scheduled job sets status expired for every referral whose valid_until date is before today and runs at least once per day; a booking attempt with an expired referral returns HTTP 403. | TC-FR-11 |
| FR-12 | The system shall close a referral after the visit for which it was used. | Functional | Must | When the doctor marks the related appointment as completed, the referral status becomes closed; a closed referral cannot change status again. | TC-FR-12 |
| FR-13 | The system shall show a patient own referrals with their statuses. | Functional | Must | The list contains only the patient's own referrals, each with one of the statuses issued, used, closed, expired or cancelled; requesting another patient's referral returns HTTP 403. | TC-FR-13 |
| FR-14 | The system shall show a doctor the own schedule with the booked patients for a chosen day. | Functional | Must | The response contains only appointments of this doctor on the chosen date, ordered by start time; requesting another doctor's schedule returns HTTP 403. | TC-FR-14 |
| FR-15 | The system shall let a clinic administrator create, edit and deactivate doctors of the own clinic. | Functional | Must | After deactivation the doctor is not returned by search (FR-3); an administrator of another clinic cannot change this doctor (HTTP 403 or no access in Django admin). | TC-FR-15 |
| FR-16 | The system shall let a clinic administrator create weekly schedules and vacations of doctors. | Functional | Must | After a vacation is added for a period, no slot of this doctor in the period is returned by search (FR-3). | TC-FR-16 |
| FR-17 | The system shall let a clinic administrator book an appointment for a patient. | Functional | Could | An appointment created by an administrator for a patient of the own clinic has the same hold and constraint checks as FR-5 and FR-6; for a patient of another clinic the response is HTTP 403. | TC-FR-17 |
| FR-18 | The system shall let a clinic administrator cancel an appointment on behalf of the clinic. | Functional | Could | The appointment status becomes cancelled and the patient receives a notice by e-mail within 1 minute. | TC-FR-18 |
| FR-19 | The system shall show a clinic administrator the list of appointments of the own clinic. | Functional | Could | The list contains only appointments of doctors of this clinic for the chosen period. | TC-FR-19 |
| FR-20 | The system shall send a patient an e-mail reminder 24 hours before each booked appointment. | Functional | Must | For each appointment with status booked one e-mail is sent 24 h before the start (tolerance 5 minutes); no reminder is sent for a cancelled appointment; after a restart of the worker the same reminder is not sent twice. | TC-FR-20 |
| FR-21 | The system shall send a patient an e-mail after booking and after cancellation. | Functional | Should | The e-mail is sent within 1 minute after the status change and contains the doctor, date and time. | TC-FR-21 |

## A.2 Non-functional requirements

| ID | Category | Requirement | Priority | Acceptance criterion (measurable) | Test ID |
|----|----------|-------------|----------|-----------------------------------|---------|
| NFR-1 | Data integrity | The system shall never store two overlapping active appointments of one doctor. | Must | In 10 runs of 100 simultaneous booking requests for one slot, every run ends with exactly 1 appointment; an insert of an overlapping appointment is rejected by the database (PostgreSQL exclusion constraint). | TC-NFR-1 |
| NFR-2 | Performance | The nearest-slot search shall respond within 1 second. | Must | With 100 doctors and a 14-day horizon on the synthetic data, the response time of the search is at most 1.0 s in each of 20 consecutive measurements. | TC-NFR-2 |
| NFR-3 | Performance | The API shall respond within 500 ms for 95% of requests under load. | Must | In a Locust test with 200 concurrent users for 5 minutes, the 95th percentile of the response time is at most 500 ms. | TC-NFR-3 |
| NFR-4 | Security | Passwords shall be stored only as salted hashes and tokens shall expire. | Must | No API response contains a password or a hash; the database column holds a hash with a salt (Django PBKDF2 or stronger); an expired access token returns HTTP 401. | TC-NFR-4 |
| NFR-5 | Security | The system shall limit data access by role. | Must | A patient cannot read another patient's appointments or referrals (HTTP 403); a doctor cannot read another doctor's schedule (HTTP 403); an administrator cannot change data of another clinic; one automated test per role pair passes. | TC-NFR-5 |
| NFR-6 | Maintainability | Backend automated tests shall cover at least 70% of the code. | Must | The pytest-cov report in CI shows line coverage of at least 70% for the backend; a pull request below 70% fails the check. | TC-NFR-6 |
| NFR-7 | Deployment | The whole system shall start with one command. | Must | On a clean machine with Docker, the command docker compose up starts frontend, backend, worker, beat, db and redis, and the health URL of the backend returns HTTP 200 within 120 s. | TC-NFR-7 |
| NFR-8 | Usability | A new patient shall be able to book an appointment quickly. | Should | In a session with 5 participants who have not used the system, at least 4 of 5 complete the booking from the home page in at most 2 minutes. | TC-NFR-8 |

## A.3 Coverage of the user goals of Sketch 1

| User | Goal | Requirement |
|------|------|-------------|
| Patient | Register and log in | FR-1 |
| Patient | Search for the five best free slots | FR-2, FR-3, FR-4 |
| Patient | Book a slot (held for 5 minutes) | FR-5, FR-6 |
| Patient | Cancel or reschedule an appointment | FR-7, FR-8, FR-21 |
| Patient | View referrals and their status | FR-10, FR-11, FR-13 |
| Doctor | View own schedule | FR-14 |
| Doctor | Issue an electronic referral | FR-9 |
| Doctor | Close a referral after the visit | FR-12 |
| Doctor | View the booked patients for a day | FR-14 |
| Clinic administrator | Add and edit doctors | FR-15 |
| Clinic administrator | Create and change doctor schedules | FR-16 |
| Clinic administrator | Book an appointment for a patient | FR-17 (Could) |
| Clinic administrator | Cancel an appointment on behalf of the clinic | FR-18 (Could) |
| Clinic administrator | View the appointments of the clinic | FR-19 (Could) |
| E-mail service | Receive appointment reminders | FR-20 |
| E-mail service | Receive cancellation notices | FR-21 |
| E-mail service | Receive referral expiry warnings | FR-11 (the expiry itself); the warning e-mail is moved out of the course scope, see A.4 |

## A.4 Changes from the Project Sketch

- R1 (e-mail and password) is now FR-1 (IIN or phone and password), to agree with `docs/06-requirements.md` (F1).
- The reminder 2 hours before the visit and the warning e-mail before a referral expires are moved out of the course scope (effort estimate, [`07-effort-and-sprint-plan.md`](07-effort-and-sprint-plan.md)). FR-20 keeps the 24-hour reminder.
- FR-17, FR-18 and FR-19 (administrator books or cancels for a patient, clinic appointment list) have priority Could and are not planned. FR-8 and FR-21 have priority Should.
- Quality requirements R13 to R15 of the Sketch are now NFR-2, NFR-3, NFR-5 and NFR-7; NFR-1, NFR-4, NFR-6 and NFR-8 are added.

## A.5 Won't (outside this course)

Telegram bot; Family profiles; Map of clinics and sorting by distance; Waitlist; Live queue; No-show prediction; Patient route (chain of steps); Integration with Damumed and eGov; Payments and telemedicine.
