# Decisions

Choices that were made, and why. Newest at the bottom. IDs are sequential and never reused.

**Status values:** `proposed` (written by an assistant or awaiting review), `accepted` (set by a person), `superseded by D-nnn`.
Entries are never deleted. When a decision changes, add a new one and mark the old one superseded.

---

## D-001 Free-shipping threshold is inclusive

- **Status:** accepted
- **Date:** 2026-02-18
- **Decided by:** M. Okafor (Product)
- **Context:** Support saw inconsistent quotes around the threshold.
- **Decision:** Orders with a subtotal at or above the threshold ship free.
- **Alternatives considered:** Strictly above the threshold (rejected: does not match the published offer "free shipping on orders of 50 or more").
- **Consequences:** Boundary behaviour must be covered by a test.
- **Source:** `docs/runbook.md`, incident 2026-02.
- **Related:** none

## D-002 Zone rates change only with Finance sign-off

- **Status:** accepted
- **Date:** 2025-11-21
- **Decided by:** Checkout team lead
- **Context:** Zone C undercharge incident.
- **Decision:** No change to `ZONE_RATES` without a linked Finance approval.
- **Alternatives considered:** Code-owner review only (rejected: reviewers cannot verify rates).
- **Consequences:** Rate changes take longer.
- **Source:** `docs/runbook.md`, incident 2025-11.
- **Related:** none
