# Tasks

One entry per task, newest at the bottom. IDs are sequential and never reused.

**Status values:** `todo`, `doing`, `blocked`, `done`, `dropped`.
A task becomes `done` only when *Evidence* says what was run and what the result was.

---

## T-001 Reject negative subtotal and weight

- **Status:** done
- **Owner:** J. Lindqvist
- **Opened:** 2026-02-24
- **Closed:** 2026-02-25
- **Branch / PR:** `fix/T-001-negative-input`, PR 17
- **Goal:** Raise `ValueError` for negative subtotal or weight.
- **Notes:** none
- **Evidence:** `python -m unittest discover -s tests -v` passed, 5 of 5.
- **Not verified:** nothing outstanding
- **Next action:** none
