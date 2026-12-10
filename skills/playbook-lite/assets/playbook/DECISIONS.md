# Decisions

Choices that were made, and why. Newest at the bottom. IDs are sequential and never reused.

**Status values:** `proposed` (written by an assistant or awaiting review), `accepted` (set by a person), `superseded by D-nnn`.
Entries are never deleted. When a decision changes, add a new one and mark the old one superseded.

---

## D-001 Example: validate input on the server as well as in the browser

- **Status:** accepted
- **Date:** 2026-01-12
- **Decided by:** A. Rivera
- **Context:** The export form only checked dates in the browser, and a scripted request bypassed the check.
- **Decision:** Every form rule is enforced in the server handler. Browser checks are kept for user feedback only.
- **Alternatives considered:** Browser-only validation (rejected: bypassable). A shared validation library for both sides (deferred: more work than the current forms justify).
- **Consequences:** Each new form rule is written twice until a shared library exists.
- **Source:** Review discussion on PR 40.
- **Related:** T-001

Delete this example once the first real decision is recorded.
