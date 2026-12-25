# H. Traceability Table

PA2, Online Doctor Appointment System. Version 1.1, 25 December 2026. Authors: Yerkegali Yergali, Aigerim Askarova. Supervisor: Zhibek Sarsenova.

One row per requirement of component A. Columns: backlog items of component B, architecture components of component D (names as in the diagrams), test identifier of component A and the status of the test.

| Requirement | Priority | Backlog items | Architecture component | Test ID | Test location | Test status |
|-------------|----------|---------------|------------------------|---------|---------------|-------------|
| FR-1 | Must | BL-03, BL-25 | accounts | TC-FR-1 | tests/test_accounts.py | planned (sprint 1) |
| FR-2 | Must | BL-02, BL-05, BL-26 | catalog | TC-FR-2 | tests/test_catalog.py | planned (sprint 1) |
| FR-3 | Must | BL-02, BL-07, BL-08, BL-26 | scheduling | TC-FR-3 | tests/test_scheduling.py::test_top5_no_overlap | planned (sprint 2) |
| FR-4 | Must | BL-08 | scheduling | TC-FR-4 | tests/test_scheduling.py::test_score_and_order | planned (sprint 2) |
| FR-5 | Must | BL-09, BL-26 | booking, Redis | TC-FR-5 | tests/test_booking_poc.py::test_second_patient_cannot_hold_a_held_slot, ::test_hold_expires_after_five_minutes, ::test_booked_slot_cannot_be_held | implemented (proof of concept), passing |
| FR-6 | Must | BL-09, BL-26 | booking, PostgreSQL | TC-FR-6 | tests/test_booking_poc.py::test_100_simultaneous_requests_give_exactly_one_appointment, ::test_confirm_without_valid_hold_is_rejected | implemented (proof of concept), passing |
| FR-7 | Must | BL-10, BL-27 | booking | TC-FR-7 | tests/test_booking_poc.py::test_cancelled_slot_can_be_booked_again; the HTTP 403 part in tests/test_booking.py | partly implemented; 403 part planned (sprint 1) |
| FR-8 | Should | BL-11, BL-28 | booking | TC-FR-8 | tests/test_booking.py::test_reschedule_atomic | planned (sprint 4) |
| FR-9 | Must | BL-12, BL-29 | referrals | TC-FR-9 | tests/test_referrals.py::test_issue | planned (sprint 2) |
| FR-10 | Must | BL-12 | referrals, booking | TC-FR-10 | tests/test_referrals.py::test_gated_booking | planned (sprint 2) |
| FR-11 | Must | BL-13 | referrals, Celery Beat | TC-FR-11 | tests/test_referrals.py::test_expiry_job | planned (sprint 2) |
| FR-12 | Must | BL-13, BL-29 | referrals | TC-FR-12 | tests/test_referrals.py::test_close_after_visit | planned (sprint 2) |
| FR-13 | Must | BL-12, BL-27 | referrals | TC-FR-13 | tests/test_referrals.py::test_patient_list | planned (sprint 2) |
| FR-14 | Must | BL-18, BL-29 | booking | TC-FR-14 | tests/test_booking.py::test_doctor_day_schedule | planned (sprint 3) |
| FR-15 | Must | BL-16, BL-30 | Django admin, catalog | TC-FR-15 | tests/test_admin.py::test_doctor_management | planned (sprint 3) |
| FR-16 | Must | BL-07, BL-16 | Django admin, scheduling | TC-FR-16 | tests/test_admin.py::test_vacation_removes_slots | planned (sprint 3) |
| FR-17 | Could | BL-17, BL-30 | booking | TC-FR-17 | tests/test_admin_booking.py | planned only if capacity remains (Could) |
| FR-18 | Could | BL-17, BL-30 | booking, notifications | TC-FR-18 | tests/test_admin_booking.py | planned only if capacity remains (Could) |
| FR-19 | Could | BL-17, BL-30 | booking | TC-FR-19 | tests/test_admin_booking.py | planned only if capacity remains (Could) |
| FR-20 | Must | BL-14 | notifications, Celery worker, Celery Beat | TC-FR-20 | tests/test_notifications.py::test_reminder_once | planned (sprint 3) |
| FR-21 | Should | BL-15 | notifications, Celery worker | TC-FR-21 | tests/test_notifications.py::test_notice_within_minute | planned (sprint 3) |
| NFR-1 | Must | BL-09, BL-22 | PostgreSQL, booking | TC-NFR-1 | tests/test_booking_poc.py::test_exclusion_constraint_rejects_overlapping_appointment, ::test_100_simultaneous_requests_give_exactly_one_appointment, ::test_constraint_alone_gives_one_appointment_but_may_deadlock; experiments/e2_concurrency.py | implemented (proof of concept), passing |
| NFR-2 | Must | BL-06, BL-19 | scheduling | TC-NFR-2 | load/test_search_time.py | planned (sprint 3) |
| NFR-3 | Must | BL-06, BL-19 | REST API | TC-NFR-3 | load/locustfile.py | planned (sprint 3) |
| NFR-4 | Must | BL-03 | accounts | TC-NFR-4 | tests/test_security.py::test_password_hash_and_token_expiry | planned (sprint 1) |
| NFR-5 | Must | BL-04 | REST API | TC-NFR-5 | tests/test_security.py::test_role_access | planned (sprint 2) |
| NFR-6 | Must | BL-20 | CI | TC-NFR-6 | CI job: pytest --cov-fail-under=70 | planned (sprint 1, enforced in sprint 3) |
| NFR-7 | Must | BL-01, BL-23 | Docker Compose | TC-NFR-7 | CI job: docker compose up and health check | planned (sprint 1) |
| NFR-8 | Should | BL-31, BL-32 | Web app | TC-NFR-8 | docs/usability-sessions.md | planned (sprint 3, Should) |

## H.1 Explanation of cells that need it

- **No test is passing yet** for most rows: the tests are written together with the item in the sprint shown. Only the rows FR-5, FR-6, FR-7 (partly) and NFR-1 have passing tests (the proof of concept). A row with status 'planned' is not an empty cell: the test name and the sprint are fixed.
- **NFR-6 and NFR-7:** the architecture component is the CI pipeline and the Docker Compose deployment, which are not boxes in the container diagram (the diagram shows the services that Docker Compose starts). The Docker Compose services are listed in D.6.
- **FR-17 to FR-19 (Could):** backlog items BL-17 and BL-30 exist but are not planned in a sprint (see G.2); their tests are written only if the items are done.
- **FR-15, FR-16:** the component is Django admin (a part of the `backend` service, in the container diagram) and the modules `catalog` and `scheduling`.

## H.2 Every architecture component serves a requirement

| Component | Requirements |
|-----------|--------------|
| Web app | FR-1, FR-2, FR-3, FR-5 to FR-9, FR-12 to FR-14, NFR-8 |
| REST API (API layer) | NFR-3, NFR-5, NFR-6 |
| accounts | FR-1, NFR-4 |
| catalog | FR-2, FR-15 |
| scheduling | FR-3, FR-4, FR-16, NFR-2 |
| booking | FR-5 to FR-8, FR-14, FR-17 to FR-19, NFR-1 |
| referrals | FR-9 to FR-13 |
| notifications | FR-20, FR-21 |
| Django admin | FR-15, FR-16 |
| Celery worker, Celery Beat | FR-11, FR-20, FR-21 |
| PostgreSQL | NFR-1 and all functional requirements that store data |
| Redis | FR-5, FR-20, FR-21 (hold and task broker) |
| Email server (SMTP) | FR-20, FR-21 |
