# Runbook

## Changing zone rates

1. Get written sign-off from Finance on the new values. Link the approval in the pull request.
2. Change `ZONE_RATES` in `shipcalc/zones.py`.
3. Run the full test suite.
4. Ask the release team for a release. Do not publish yourself.

This procedure exists because of the November 2025 incident below.

## Reproducing a customer quote

Run `python -m shipcalc <subtotal> <zone> <weight_kg>` with the values from the order.

## Incidents

### 2025-11 Zone C undercharge

A zone C rate was edited from 9.75 to 7.95 during an unrelated refactor, without Finance approval. It shipped in 1.3.0 and undercharged national orders for three days before Finance noticed. Fixed in 1.3.1. Since then: no zone rate change without Finance sign-off.

### 2026-02 Threshold confusion

Support reported that the free-shipping threshold was applied inconsistently in quotes. Product confirmed the intended rule: orders at or above the threshold ship free. The threshold is inclusive.
