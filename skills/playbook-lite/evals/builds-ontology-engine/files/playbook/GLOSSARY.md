# Glossary

The project's vocabulary: what each term means here, what else it is called, and how it relates to other things. Alphabetical. Search this file before using or defining a term.

**Status values:** `proposed` (written by an assistant or awaiting review), `accepted` (set by a person), `superseded` (kept for history, with a pointer to the replacement).

**Relation words** to keep entries consistent: `is a`, `part of`, `depends on`, `produces`, `replaces`, `same as`, `not the same as`.

If two sources define a term differently, record both under *Definition* with their sources instead of choosing one.

---

## Threshold

- **Status:** accepted
- **Definition:** The order subtotal at or above which shipping is free.
- **Also called:** free-ship limit
- **Relations:** part of Rates module
- **Where it lives:** `shipcalc/rates.py`, `FREE_SHIPPING_THRESHOLD`
- **Source:** `docs/architecture.md`, Vocabulary; D-001
- **Related:** D-001

## Zone

- **Status:** accepted
- **Definition:** A delivery region code, A (local) to D (remote), mapped to a base rate.
- **Also called:** band (older tickets)
- **Relations:** part of Zone table
- **Where it lives:** `shipcalc/zones.py`
- **Source:** `docs/architecture.md`, Vocabulary
- **Related:** D-002
