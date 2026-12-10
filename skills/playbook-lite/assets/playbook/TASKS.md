# Tasks

One entry per task, newest at the bottom. IDs are sequential and never reused.

**Status values:** `todo`, `doing`, `blocked`, `done`, `dropped`.
A task becomes `done` only when *Evidence* says what was run and what the result was.

---

## T-001 Example: add input validation to the export form

- **Status:** done
- **Owner:** A. Rivera (with AI assistant)
- **Opened:** 2026-01-12
- **Closed:** 2026-01-13
- **Branch / PR:** `feature/T-001-export-validation`, PR 42
- **Goal:** Reject export requests where the end date is before the start date.
- **Notes:** Followed D-001 (validate on the server, not only in the browser).
- **Evidence:** `npm test` passed, 148 of 148, including 3 new cases in `export.test.ts`. Checked manually in the staging form: an inverted date range shows the error and sends no request.
- **Not verified:** Behavior in the legacy mobile view.
- **Next action:** none

Delete this example once the first real task is recorded.
