# Project playbook

The first file every session reads. Keep it short enough to read in two minutes and true enough to trust. Write `TODO` rather than a guess.

## Overview

- **Project:** shipcalc, the shipping cost calculator called by the order service at checkout.
- **Users:** the order service; support staff through the command line.
- **Owner:** Checkout team. Zone rates are owned by Finance.
- **Repository layout:** `shipcalc/` (library and CLI), `tests/`, `docs/` (architecture, runbook).

## How to build and check

- **Build:** none
- **Test:** `python -m unittest discover -s tests -v`
- **Run locally:** `python -m shipcalc <subtotal> <zone> <weight_kg>`
- **Release path:** the release team tags and publishes. Developers and assistants stop at a pull request.

## Constraints

- Do not change `ZONE_RATES` without linked Finance approval (see `docs/runbook.md`).
- Standard library only.

## Current state

- **Last updated:** 2026-03-02
- **Working:** rates, zones, CLI at 1.4.2
- **In progress:** see `TASKS.md`
- **Known problems:** none recorded

## Next actions

1. None queued.

## Preferences

- Small pull requests, one task each.
