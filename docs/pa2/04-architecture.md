# D. Architecture Diagrams

PA2, Online Doctor Appointment System. Version 1.1, 25 December 2026. Authors: Yerkegali Yergali, Aigerim Askarova. Supervisor: Zhibek Sarsenova.

All diagrams use the same names as the source code (`src/backend`: modules `catalog`, `booking`, and the planned `accounts`, `scheduling`, `referrals`, `notifications`) and as the Docker Compose services. They redraw the one-page system of Sketch 5 and the earlier draft of [`../07-architecture.md`](../07-architecture.md) for the scope of this course (MVP; Won't items are removed). Each diagram has a title, a legend and labeled relationships.

## D.1 C4 level 1: System context

![C4 context](diagrams/c4-context.png)

Source: [`diagrams/c4-context.dot`](diagrams/c4-context.dot) (Graphviz).

## D.2 C4 level 2: Containers

![C4 containers](diagrams/c4-container.png)

Source: [`diagrams/c4-container.dot`](diagrams/c4-container.dot).

## D.3 C4 level 3: Components of the REST API

![C4 components](diagrams/c4-component.png)

The red box is the riskiest part chosen in Sketch 4; its proof of concept is in `src/backend/booking` and `src/backend/tests` (see [`06-poc-report.md`](06-poc-report.md)). Source: [`diagrams/c4-component.dot`](diagrams/c4-component.dot).

## D.4 UML sequence diagram: core scenario

The scenario of the patient from the choice of specialty to a confirmed booking, with the alternative endings (slot already held; slot already booked; overlap rejected by the database).

![Sequence diagram](diagrams/sequence-booking.png)

Source: [`diagrams/sequence-booking.svg`](diagrams/sequence-booking.svg).

Text version (UML, Mermaid; GitHub renders it):

```mermaid
sequenceDiagram
  actor P as Patient
  participant W as Web app
  participant A as REST API
  participant R as Redis
  participant D as PostgreSQL
  participant C as Celery worker
  P->>W: Choose specialty
  W->>A: GET /slots/nearest
  A->>D: SELECT doctors, schedules, appointments
  D-->>A: rows
  A-->>W: five best ranked slots
  P->>W: Select a slot
  W->>A: POST /slots/hold
  A->>R: SET hold NX EX 300
  alt slot already held
    A-->>W: 409 slot is taken
  else hold created
    A->>D: SELECT overlapping active appointment
    alt slot already booked
      A->>R: release own hold
      A-->>W: 409 slot is taken
    else slot free
      A-->>W: 201 hold id (5 minutes)
      P->>W: Confirm booking
      W->>A: POST /appointments (hold id)
      A->>R: GET hold, check the owner
      A->>D: BEGIN, SELECT ... FOR UPDATE, INSERT
      alt overlap rejected by the exclusion constraint
        D-->>A: constraint violation, ROLLBACK
        A->>R: release own hold
        A-->>W: 409 choose another slot
      else saved
        D-->>A: COMMIT
        A->>R: release own hold
        A->>C: enqueue e-mail tasks (through Redis, planned)
        A-->>W: 201 booked
      end
    end
  end
```

API paths are under `/api/v1`. The proof of concept implements the part from `POST /slots/hold` to `201 booked`, without the e-mail tasks. A failure of Redis or PostgreSQL gives HTTP 503.

## D.5 Data model

The full model has 13 entities ([`diagrams/data-model.png`](diagrams/data-model.png), source `diagrams/src/er.mmd`). WAITLIST_ENTRY, REFERRAL_STEP and AUDIT_LOG belong to Won't items of this course and are not created. The view below shows the main entities of the MVP and their relationships (UML class notation in Mermaid, crow's foot cardinality).

```mermaid
erDiagram
  USER ||--o{ PATIENT_PROFILE : owns
  USER ||--o| DOCTOR : "works as"
  USER ||--o{ NOTIFICATION : receives
  CLINIC ||--o{ DOCTOR : employs
  SPECIALTY ||--o{ DOCTOR : has
  DOCTOR ||--o{ SCHEDULE_TEMPLATE : "works by"
  DOCTOR ||--o{ SCHEDULE_EXCEPTION : has
  DOCTOR ||--o{ APPOINTMENT : conducts
  PATIENT_PROFILE ||--o{ APPOINTMENT : books
  PATIENT_PROFILE ||--o{ REFERRAL : receives
  DOCTOR ||--o{ REFERRAL : issues
  SPECIALTY ||--o{ REFERRAL : "refers to"
  REFERRAL |o--o{ APPOINTMENT : "is used by"
  APPOINTMENT {
    uuid id PK
    uuid patient_id FK
    uuid doctor_id FK
    uuid referral_id FK "nullable"
    tstzrange time_range "EXCLUDE overlap per doctor"
    string status "booked, cancelled, in_progress, completed, no_show"
  }
  REFERRAL {
    uuid id PK
    uuid patient_id FK
    uuid issued_by FK
    uuid specialty_id FK
    string status "issued, used, closed, expired, cancelled"
    date valid_until
  }
  DOCTOR {
    uuid id PK
    uuid user_id FK
    uuid clinic_id FK
    uuid specialty_id FK
    int slot_minutes
  }
```

Key decisions: slots are not stored but generated on request (ADR-2); `APPOINTMENT.time_range` is a PostgreSQL `tstzrange` with an exclusion constraint (`doctor_id =`, `time_range &&`, only for active statuses) (ADR-1). The proof of concept uses a reduced `Appointment(doctor, patient_id, time_range, status)` without the patient table.

## D.6 Consistency of names

| Name in diagrams | Name in code or deployment |
|------------------|----------------------------|
| Web app | Docker Compose service `frontend` |
| REST API | Django project, `/api/v1/`, service `backend` |
| booking | Django app `booking` (exists in the proof of concept) |
| catalog | Django app `catalog` (exists in the proof of concept) |
| accounts, scheduling, referrals, notifications | Django apps with the same names (planned) |
| Celery worker, Celery Beat | services `worker`, `beat` |
| PostgreSQL, Redis | services `db`, `redis` |
| APPOINTMENT, DOCTOR | models `booking.Appointment`, `catalog.Doctor` |
