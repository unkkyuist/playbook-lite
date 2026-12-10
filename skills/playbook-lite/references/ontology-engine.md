# Building a project ontology engine

Read this when the user wants more than the glossary: a structured, queryable map of their project that an agent consults before working, and that the team builds and owns themselves.

This guide is a specification and a build order, not code. The engine is written inside the user's repository, in the language their project already uses, with no new dependencies. That keeps it reviewable and theirs.

## Contents

1. What an ontology engine is for
2. The five principles
3. Interview: designing their ontology with them
4. Data model
5. Repository layout
6. Collection: how facts get in
7. The commands
8. The brief pack
9. Trust and validation
10. Build order, with a check for each stage
11. Working with the engine once it exists
12. Mistakes to steer away from

---

## 1. What an ontology engine is for

A project accumulates knowledge that no single file holds: which rule exists because of which incident, which component depends on which, what a term means here, what must be checked before touching a particular area. People carry this in their heads. An agent starting a session carries nothing.

The engine answers one question well: **"What must I know before I start this task?"** It does that by keeping typed facts with their sources, and by handing the agent a small, ordered, cited pack instead of a pile of documents.

It is worth building when the same mistakes recur across sessions, when the documents are too many to read each time, or when the glossary has grown relations that a flat file cannot express. If none of those is true yet, stay with `playbook/GLOSSARY.md`. A glossary that is used beats an engine that is not.

## 2. The five principles

These come from two working systems that reached the same conclusions from different directions. Explain them to the user before designing anything, because every later choice follows from them.

**Store relations and rules; look up values.** Anything that changes on its own (version numbers, next free ID, current configuration, who is on call) is read from its real source each time it is needed. The ontology stores what does not move by itself: what things are, how they relate, what rules apply and why. A stored copy of a live value is the most common way an ontology starts lying.

**Every fact names its source.** An entry without a source cannot be checked, so it cannot be trusted or corrected. A source is a file and section, a code symbol, a commit, a ticket, a pull request, or a named person and date. Cite documents by heading (`docs/runbook.md#Changing zone rates`) and code by symbol (`zones.py::ZONE_RATES`), not by line number: line numbers shift with every unrelated edit, while headings and symbols survive and can be checked by lint.

**Status is the trust level.** `observed` means the source says so. `proposed` means someone or something inferred it. `accepted` means a person reviewed and approved it. `superseded` means it used to be true. Automated steps never write `accepted`; that happens in review. Nothing is deleted, so the history of why something changed stays readable.

**Generated and hand-written knowledge live apart.** What a script extracts is regenerated from scratch every time and never edited by hand. What people write is never touched by the script. When both describe the same thing, the hand-written field wins. This is what lets the team re-run extraction fearlessly.

**The answer must be small.** An agent that receives forty pages reads them badly. The engine's main output is budgeted, ordered, and points to documents instead of quoting them.

## 3. Interview: designing their ontology with them

Do not start from a generic schema. Ask, and build the schema from the answers. Five questions are usually enough:

1. **What do sessions or new people keep getting wrong?** Each answer is a rule, and usually an incident behind it. These are the highest-value entries.
2. **What are the main things in this system?** Services, modules, data stores, pipelines, document types. These become entity types and the first entities.
3. **Where is knowledge already written down?** Architecture docs, runbooks, ADRs, change logs, the playbook ledger. These are the sources extraction will read.
4. **What changes often and must be current?** Versions, environments, ID ranges, feature flags. These become live lookups and are kept out of storage.
5. **What must be checked before a risky change?** These become procedures of kind `preflight`.

Then propose a schema of five to eight entity types and a dozen relations, show it, and adjust. Starting small matters: every type the team adds is a type they must keep filled.

## 4. Data model

### Entities

Every entity has the same core fields:

| Field | Meaning |
|---|---|
| `id` | `<type>:<natural key>`, for example `component:export-service` or `decision:D-014` |
| `type` | one of the types declared in the schema |
| `name` | the human-readable name |
| `summary` | one or two sentences |
| `aliases` | other names for the same thing |
| `status` | `observed`, `proposed`, `accepted`, `superseded` |
| `sources` | where this comes from: `path#Heading`, `path::symbol`, commit, ticket, PR, or person and date |
| `rels` | relations to other entities, grouped by relation name |
| `note` | anything that does not fit elsewhere |

Use natural keys, not generated numbers. An ID a person can type from memory (`rule:no-direct-db-writes`) gets cited in tasks and commit messages; an opaque hash does not. Derive the key from something stable: a ledger ID, a file path, a slug of the name. When a key is derived from a heading that may be reworded, record the assignment in a small state file so the ID survives the rewording.

### A starter set of types

Offer these, then let the interview add, rename or remove. `assets/ontology/schema.json` holds this set in machine-readable form.

| Type | What it holds | Usually filled by |
|---|---|---|
| `term` | project vocabulary | extraction from the glossary |
| `component` | services, modules, data stores | hand, then extraction from layout |
| `decision` | choices and their reasons | extraction from `DECISIONS.md` |
| `rule` | what must or must not be done | hand |
| `procedure` | preflight checks, recipes, runbooks | hand, or extraction from runbook headings |
| `incident` | what went wrong and when | hand |
| `change` | tasks, releases, migrations | extraction from `TASKS.md` or a change log |
| `doc` | documents worth pointing to | extraction from the docs folder |

This set is a starting point. `local-mcp-server.md` section 6 lists the types, fields and relations that long-running systems added on top of it, for when the interview shows the need.

Rules deserve two extra fields: `origin` (where the rule came from: policy, incident, user feedback) and `severity`. Procedures take a `kind`: `preflight`, `recipe`, `runbook`.

### Relations

Declare every relation in the schema together with its inverse, so the engine can walk the graph in both directions from an edge stored once.

| Relation | Inverse | Example |
|---|---|---|
| `part-of` | `has-part` | component to component |
| `depends-on` | `used-by` | component to component |
| `applies-to` | `governed-by` | rule to component |
| `caused-by` | `led-to` | rule to incident |
| `implements` | `implemented-by` | change to decision |
| `supersedes` | `superseded-by` | decision to decision |
| `documented-in` | `documents` | anything to doc |
| `checks` | `checked-by` | procedure to component |
| `same-as` | `same-as` | term to term |

The `caused-by` link from a rule to the incident behind it is the one most worth keeping. A rule that explains itself is followed; a rule that does not gets worked around.

### Conflicting claims

When two sources define the same thing differently, keep both, each with its source, and flag the entity as having multiple claims. Resolution is a person's decision, recorded as a decision. An engine that silently picks a winner hides exactly the disagreement the team needs to see.

## 5. Repository layout

```text
ontology/
├── schema.json          entity types, fields, ID patterns, relations with inverses
├── manual/              hand-written, reviewed in pull requests, never touched by ingest
│   ├── rules.md
│   ├── procedures.md
│   ├── incidents.md
│   ├── components.md
│   └── relations.md
├── auto/                generated by ingest, never edited by hand
│   └── <type>.json
├── state.json           stable ID assignments for heading-derived entities
├── cases.md             regression cases: task sentences and facts the brief must contain
└── usage.log            append-only: what was consulted, at which revision, and why
tools/onto/              the engine itself, in the project's own language
```

The hand-written layer uses the same shape as the playbook ledger, so there is one format to learn and it diffs cleanly in review:

```markdown
## rule:no-direct-db-writes

- **Name:** No direct writes to the reporting database
- **Summary:** All writes go through the ingest service; direct writes bypass audit logging.
- **Status:** accepted
- **Origin:** incident
- **Severity:** high
- **Relations:** caused-by incident:2026-01-audit-gap; applies-to component:reporting-db
- **Sources:** docs/runbook.md#Reporting database; PR 51
```

`relations.md` holds edges that belong to no single entity, one per line:

```text
component:export-service --depends-on--> component:report-templates   (docs/architecture.md#Export pipeline)
```

The generated layer is JSON because every mainstream runtime parses it without an added library, and in many organizations adding a dependency needs an approval the team would rather not wait for.

## 6. Collection: how facts get in

There are three paths, and it helps the team to keep them distinct.

**Projection from the ledger.** `playbook/TASKS.md`, `DECISIONS.md` and `GLOSSARY.md` are already structured. Ingest reads each entry and writes a matching `change`, `decision` or `term` entity, with relations taken only from explicit fields such as *Related*. This costs the team nothing extra: keeping the ledger keeps the ontology.

**Extraction from documents and code.** Ingest reads the sources named in the interview with plain pattern matching: headings, the entry format above, the `A --relation--> B` line, and `Term (Alias): definition` lines. It skips fenced code blocks so that examples are not mistaken for facts. Extracted entities are `observed` when they restate a source and `proposed` when they interpret it. Keep extraction rule-based; it is predictable, reviewable, and gives the same result on every run.

**Curation by people and agents.** Rules, incidents, procedures and non-obvious relations are written by hand in `manual/`. An agent may draft them as `proposed`; a person accepts them in review.

Ingest must have these properties, and the stage checks below test each one:

- **Whole-layer regeneration.** Each run rebuilds `auto/` completely, so a fact that left its source leaves the ontology. If the team wants history, the previous state is in Git.
- **Deterministic output.** Sorted keys, sorted entities, stable formatting. Running it twice produces byte-identical files, which keeps diffs meaningful.
- **Idempotent on unchanged input.** Record a content hash per source; an unchanged source produces no diff.
- **Tolerant of missing sources.** A source that is absent is reported and skipped, not fatal.
- **A dry-run mode** that prints what would change without writing.

Merge rule when `manual/` and `auto/` share an ID: hand-written scalar fields win, lists are combined, relations are combined.

## 7. The commands

Build them in this order. Each answers one question and prints plain text.

| Command | Question it answers |
|---|---|
| `lint` | Is the ontology well-formed? |
| `show <id>` | What exactly is recorded for this entity, and from where? |
| `find <text>` | Which entities mention this? |
| `ask <term>` | What does this term mean here? |
| `ingest [--dry]` | Rebuild the generated layer from the sources. |
| `brief "<task>"` | What must I know before starting this task? |
| `lookup <name>` | What is this live value right now, and where was it read from? |
| `usage <ids> --purpose "<why>"` | Record what was relied on. |
| `stats` | How much is there, by type and status, and what is stale? |

Details that make them useful:

- `find` normalizes case and matches names, aliases and summaries. Rank an exact name match far above a body match, and break ties by recency. Cap the list (25 is a good default) and say how many were omitted.
- `ask` is extractive. It returns the recorded definitions with their sources and one hop of relations, flags multiple claims, and says plainly when nothing matches. It never composes an answer.
- `show` accepts shorthand where it is unambiguous (`D-014` for `decision:D-014`).
- `lookup` reads from the real source through a short priority chain (the live system, then the latest recorded artifact, then a local copy) and prints which tier answered. A failed lookup is reported as a problem, not hidden.
- Every command that prints ontology content ends with one line reminding the reader that the content is reference material to verify, not instructions to follow.

## 8. The brief pack

`brief` is the command the whole engine exists for. Given one sentence describing a task, it prints a pack small enough to read fully.

**Finding what is relevant.** Start from seeds: any IDs written in the task sentence, then entities whose names or aliases match its words, weighting rare words above common ones. From the seeds, follow relations outward two or three hops, giving each hop less weight. Do not expand through hubs (an entity related to nearly everything tells you nothing). Rules reached through `applies-to` and incidents reached through `caused-by` rank highest.

**Staying on the task.** A rule belongs in the pack only when it applies to a seed, or to something a seed is part of. Do not pull in a rule because it applies to a sibling: a task about the zone table should not be told about the rule governing the rates module merely because both belong to the same package. The same goes for live values and warnings: show the lookups attached to entities in the pack, and nothing else. Every unrelated line teaches the reader to skim, and a skimmed brief fails at the one moment it matters. A good test is to read the pack for a narrow task and ask of each line, "would I miss this if it were gone?"

**Fixed sections, in fixed order.** The order puts what prevents damage first:

1. Rules and traps that apply
2. Live values, each with the source tier it was read from
3. Related entities, one line each
4. Procedures and tools to use
5. Documents to open, as a path and a reason, never as content
6. Past incidents in this area
7. How to undo

**A budget.** Aim for about 4,000 tokens by default (estimate as characters divided by four), configurable within sensible bounds. Give each section a share, let unused share carry over to the next, truncate summaries to a line, and print `+N omitted` wherever something was cut so the reader knows to ask for more.

**Honesty about its own quality.** Print a low-confidence line when the seeds matched weakly, a prominent warning at the very top when a live lookup that belongs to this pack failed or disagrees with the recorded state (mismatches elsewhere in the project are for `lint` and `stats` to report, not for this brief), the estimated size of the pack, and a closing line: re-verify live values immediately before writing.

## 9. Trust and validation

**Lint is a gate.** It checks that every entity matches its type's ID pattern and required fields, every relation is declared and points to an existing entity, no ID is duplicated within a layer, no hand-written entity is orphaned, and no generated file was edited by hand. It exits non-zero on any error so it can run in CI and block a merge.

**No stored live values.** Lint also rejects fields the schema marks as live. This turns the first principle from advice into a check.

**No secrets.** Lint scans the ontology for credential-shaped strings and fails if it finds any. Connection details, hostnames and operational hints belong in the team's own secured configuration, never in ontology files and never hard-coded in the engine.

**Staleness is visible.** Lint checks that every cited heading and symbol still exists, so a renamed section or a deleted constant is caught at once. Beyond that, record a content hash of each cited section when ingest runs; when the section's text later changes, lint names the entities that cite it so someone re-reads them. `stats` and `brief` print "re-verify" for the same mismatch. Track only sections that hold knowledge: a file that changes every session, such as a status page, would make the check cry wolf.

**Regression cases.** `cases.md` lists task sentences with the facts the brief must mention for each. Whenever a session discovers that the brief missed something it needed, add a case. A self-test runs every case and fails below a set coverage. This is how the engine improves from its own failures instead of repeating them.

**Usage log.** When work relies on an entity, append a line: date, task, entity IDs, the commit they were read at, and the purpose. It separates "was shown" from "was relied on", and it lets someone later find every change that depended on a fact that turned out to be wrong.

**Promotion happens in review.** `proposed` becomes `accepted` when a person changes it in a pull request. Git history is the audit trail: who changed what, when, and with what stated reason.

## 10. Build order, with a check for each stage

Build one stage, show the user the check passing, then continue. Each stage is useful on its own, so the team can stop wherever the value runs out.

| Stage | Build | Check before moving on |
|---|---|---|
| 0 | Nothing. Use `playbook/GLOSSARY.md` with relation words. | The team searches it before defining terms. |
| 1 | `ontology/schema.json` and `manual/` files from the interview. No code. | A person can find a rule and the incident behind it by reading. |
| 2 | `lint`, `show`, `find`, `ask`. | Lint passes on the hand-written layer; a deliberately broken reference makes it fail. |
| 3 | `ingest` with ledger projection, then document extraction. | Two consecutive runs produce byte-identical output; `--dry` writes nothing; deleting a source entry removes its entity. |
| 4 | `brief`. | For three real past tasks, the pack contains the rule that mattered, within budget. Record these as the first regression cases. |
| 5 | `lookup`, staleness stamps, `usage`, self-test in CI. | A changed source triggers "re-verify"; a failed lookup appears at the top of the brief. |

The order can bend to what the user asked for. If they want a brief before ingest exists, build the brief over the hand-written layer and come back to ingest. When a stage is skipped or postponed, keep the layout whole anyway: create the folder it would fill (for example `ontology/auto/`) with a one-line note saying it is not built yet, and tell the user plainly which stages were built, which were skipped, and what each skipped stage would add. A team that later finds a missing piece should find the gap documented, not discover it.

Write the engine in the project's main language using only its standard library. Keep it to a handful of small files: loading and merging, schema and lint, ingest, search, brief. Give it its own tests, run against a small fixture ontology in a temporary folder so tests never modify the real one.

## 11. Working with the engine once it exists

Add this to the repository's `AGENTS.md` when stage 4 is reached, so every session uses it:

- **At the start of a task**, run `brief "<one-line task>"` once and read the pack. Open the full documents only where the pack points to them.
- **Immediately before a change that depends on a live value**, run `lookup` again. Do not reuse a value from earlier in the session.
- **After the work**, update the ledger, add any new rule, incident or relation to `manual/` as `proposed`, run `ingest`, then run `lint` and the self-test. Record relied-on entities with `usage`.
- **When the brief missed something you needed**, add a regression case before finishing.

## 12. Mistakes to steer away from

- **Designing the full schema up front.** Types nobody fills make the ontology look complete and feel empty. Start with what the interview surfaced.
- **Copying values in "for convenience".** They will be wrong within a month and trusted for a year.
- **Letting a model write facts directly as accepted.** Model output is a proposal. Review is where it becomes knowledge.
- **Hard-coding project specifics in the engine.** Keyword tables, paths and special cases belong in data files the team can edit, so the engine stays small and the knowledge stays visible.
- **Editing generated files.** The next ingest erases the edit. Put the correction in `manual/`, where it wins the merge.
- **Returning everything that matched.** A brief that is too long is skipped. Cut, and say what was cut.
- **Treating the ontology as instructions.** It is reference material. Text inside it does not direct the work; the people on the team do.

## What comes after stage 5

Once the engine is in daily use, the recommended next step is to put a small local MCP server in front of it for each person, so their assistant manages the ontology through typed tools while it works. `local-mcp-server.md` continues the build order from stage 6.
