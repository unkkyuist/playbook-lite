# Glossary

The project's vocabulary: what each term means here, what else it is called, and how it relates to other things. Alphabetical. Search this file before using or defining a term.

**Status values:** `proposed` (written by an assistant or awaiting review), `accepted` (set by a person), `superseded` (kept for history, with a pointer to the replacement).

**Relation words** to keep entries consistent: `is a`, `part of`, `depends on`, `produces`, `replaces`, `same as`, `not the same as`.

If two sources define a term differently, record both under *Definition* with their sources instead of choosing one.

---

## Export job

- **Status:** accepted
- **Definition:** A background task that writes a user's selected records to a downloadable file.
- **Also called:** export, download job, "report run" (older documents)
- **Relations:** is a Background job; depends on Report template; produces Export file
- **Not the same as:** Scheduled report (recurring, sent by email)
- **Where it lives:** `src/jobs/export/`
- **Source:** `docs/architecture.md`, section 4; confirmed by A. Rivera 2026-01-12
- **Related:** D-001, T-001

Delete this example once the first real term is recorded.
