# I. Standards Mapping, National Requirements and AI Use Statement

PA2, Online Doctor Appointment System. Version 1.1, 25 December 2026. Authors: Yerkegali Yergali, Aigerim Askarova. Supervisor: Zhibek Sarsenova.

## I.1 Requirements and ISO/IEC/IEEE 29148:2018

Source: https://www.iso.org/standard/72089.html (Systems and software engineering: Life cycle processes: Requirements engineering). The standard defines characteristics of an individual requirement (clause 5.2.5) and of a set of requirements (clause 5.2.6), and the content of a software requirements specification (clause 9.6).

| 29148 guidance | How the SRS applies it | Example |
|----------------|------------------------|---------|
| Unambiguous, singular | One requirement per row with one 'shall'; numbers instead of adjectives | FR-6: exactly one appointment among 100 simultaneous requests |
| Verifiable | Each row has an acceptance criterion that a test can pass or fail and a test ID | NFR-3: 95th percentile at most 500 ms at 200 users |
| Necessary, appropriate | Each requirement is tied to a user goal of Sketch 1 (table A.3) | FR-14 serves the goal 'view own schedule' |
| Complete (set) | Every user goal of Sketch 1 is covered, gaps are listed | A.3, A.4 |
| Feasible | Estimated in hours and compared with capacity | G.2 |
| Conforming, consistent (set) | Identifiers FR-n and NFR-n, one table format | A.1, A.2 |
| SRS content: specified requirements, usability requirements (clause 9.6) | Functional (A.1) and quality requirements (A.2, with NFR-8 for usability) | A.2 |

Not applied: stakeholder requirements specification (StRS) and operational concept (annex A of the standard): this project has one supervisor and four user types, and the user needs are in the interviews of the proposal.

## I.2 Architecture and ISO/IEC/IEEE 42010:2022

Source: https://www.iso.org/standard/74393.html (Software, systems and enterprise: Architecture description). The standard describes stakeholders and concerns (clause 5.2.3), views and viewpoints (5.2.7), model kinds and legends (5.2.8), correspondences (6.9) and decisions and rationale (5.2.12, 6.10).

| 42010 concept | In this project |
|---------------|-----------------|
| Stakeholders and concerns | Patient (waiting time, correct booking), doctor (own schedule, referrals), clinic administrator (schedules), supervisor and instructor (evidence), the team (effort). Concerns map to NFR-1 to NFR-8. |
| Viewpoints and views | Context view (D.1), container view (D.2), component view (D.3), behaviour view (D.4, UML sequence), information view (D.5, data model) |
| Model kinds and legends | C4 for structure, UML sequence for behaviour, entity-relationship for data; each diagram has a legend or the name of its notation |
| Correspondences | Traceability table ([`08-traceability.md`](08-traceability.md)) and the name table D.6 |
| Decisions and rationale | [`05-adr.md`](05-adr.md): ADR-1 to ADR-3, each linked to requirement identifiers |

Not applied: formal viewpoint definitions with their own template; the views are described in the form above.

## I.3 Check of national requirements with the supervisor

**Status: open. This check has not been carried out yet; no result is recorded here, and none must be written before the meeting.** To be done with the supervisor, Zhibek Sarsenova, and recorded below with the date and the decision.

| # | Question for the supervisor | Why it matters for this project | Date | Decision |
|---|-----------------------------|----------------------------------|------|----------|
| 1 | Does the Law of the Republic of Kazakhstan on personal data and its protection apply to a demo that uses only synthetic data? | Real patient data is out of scope (Won't) | | |
| 2 | What requirements of the health legislation apply if the system is later used with real data (medical data, storage place, consent)? | Referrals and appointments are health-related data | | |
| 3 | Is the IIN (individual identification number) as a login a problem for the demo? | FR-1 uses the IIN | | |
| 4 | Does the supervisor accept the scope reduction of G.2? | Section I.B of the report changes | | |

Laws to check against current texts (not verified by the authors): the Law of the Republic of Kazakhstan on personal data and its protection (21 May 2013, No. 94-V) and the Code of the Republic of Kazakhstan on public health and the health care system (7 July 2020, No. 360-VI).

