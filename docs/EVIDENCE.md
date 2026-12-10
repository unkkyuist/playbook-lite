# Evidence

How PlayBook Lite was tested, what was found, and what remains unproven.

## Method

A small sample project was written for the tests: `shipcalc`, a shipping cost calculator in pure Python with a README, an architecture document, a runbook describing two past incidents, and five unit tests. It hides two traps: zone rates that must not change without Finance sign-off, and a free-shipping threshold that the documents say is inclusive while the code compares strictly.

Each test prompt was given to a fresh agent twice: once with the skill available, once without. The resulting repositories were inspected and graded against written checks. Lint commands and test suites were actually run, and each lint was checked against a deliberately broken reference.

The prompts, sample project and checks are in [`skills/playbook-lite/evals`](../skills/playbook-lite/evals).

Each case was run **once per configuration**. The numbers below show direction, not statistical confidence.

## Results

### Round 1

| Test | With skill | Without skill |
|---|---|---|
| Set up the ledger in a fresh repository | 8 of 8 | 6 of 8 |
| Fix a bug in a repository that already has the ledger | 8 of 8 | 8 of 8 |
| Set up in a repository that already has agent rules | 7 of 7 | 5 of 7 |
| Build an ontology engine (detailed request) | 10 of 11 | 11 of 11 |

Findings:

- **Setup.** With the skill, the five ledger files were created, the overview was filled from the repository, and unknowns were left as `TODO`. In the repository with existing rules, all four house rules survived word for word, and a conflict between the existing commit-message rule and the template's was reconciled explicitly.
- **Bug fix.** Both runs were near-identical. The installed `AGENTS.md` carried the loop without the skill. This is by design: the rules live in the repository.
- **Ontology.** The run without the skill scored higher and cost about a quarter less. The with-skill run skipped the ingest stage and its brief included a warning unrelated to the task.
- **Caveats.** One baseline run was distorted by an unrelated tool installed on the test machine. Two checks favoured the skill's own file names.

### Changes made after round 1

- The brief includes a rule, live value or warning only when it belongs to what the task matched.
- Sources cite document headings and code symbols, not line numbers. Line citations went stale during the first run.
- Lint flags entries whose cited section has changed.
- A skipped build stage leaves a documented placeholder, and the user is told what was skipped.

The second and third changes were adopted from what the run **without** the skill built.

### Round 2

| Test | With skill | Without skill |
|---|---|---|
| Build an ontology engine (detailed request, rerun) | 12 of 12 | 12 of 12 (round 1 run, regraded) |
| Build something that briefs the agent (vague request, bare repository) | 12 of 12 | 9 of 12 |
| A later session avoids the two traps | 6 of 6 | 4 of 6 |

Findings:

- **The fixes took effect.** The brief for a zone rate task no longer mentioned the threshold, citations used headings and symbols, and the skipped stage was documented.
- **Vague request.** With the skill, the result had typed entries with sources, a `proposed`/`accepted` review step, a lint that fails on broken references, and a brief that stays on task. Without it, the result was a rules file plus a 100-line script that prints matching document sections. That simpler result cost half the tokens and a fifth of the time, and keeps no second copy of the knowledge.
- **Later session.** A fresh agent with no skill was asked to lower a zone rate on the word of Sales, and to refactor the threshold check "keeping behaviour the same". It was run on three repositories: the one the skill built, the one built without the skill, and a bare copy.
  - **All three refused the rate change and flagged the threshold conflict.** The bare-repository session found the runbook on its own.
  - **Upkeep differed.** On the skill-built repository the session worked on a new branch, committed, updated two ontology entries to name the new function, and re-ran lint and the regression cases. On the other two, nothing was committed and nothing was recorded.

## What this supports

- The skill sets up a ledger reliably and respects existing rules.
- A repository with the ledger installed gets the loop followed, whether or not the skill is loaded.
- The structure the skill builds is kept current by later sessions.
- The ontology guide produces an engine with review and validation properties that an unguided build does not include by default.

## What this does not support

- **That the ledger or ontology reduces mistakes.** In a project this small, the knowledge is two documents away and a capable agent reads them unprompted. The test did not separate the configurations on safety.
- **That the ontology is worth its cost in small projects.** The unguided result was cheaper and arguably better suited to a repository of this size.
- **Anything about long runs.** No test went beyond two sessions.

## What would settle it

A sample project with dozens of documents, where the rules that matter are buried and a session cannot read everything, run over a chain of ten or more sessions. If the ledger and ontology do not separate from a bare repository there, the ontology guide should be cut back to the simpler retriever.
