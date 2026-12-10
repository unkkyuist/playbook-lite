# PlayBook Lite

A working agreement between a team and its AI coding agents, delivered as an agent skill and kept as plain Markdown in your repository.

There is no server, database, executable or script. The skill is a set of text files: instructions for the agent, a design guide, and templates it copies into your repository. Nothing in it makes a network call. Git is the audit trail.

## What it gives you

- **One loop** every AI session follows: read context, record the plan, implement, update knowledge, record, test, deploy, clean up.
- **One place for project memory**, so a new session or a new person starts from what the last one learned.
- **Evidence before "done"**: a task closes only when the check that proves it is written down.
- **Human approval of knowledge**: what the agent infers stays `proposed` until a person accepts it.

## What is in the package

```text
playbook-lite/
├── SKILL.md                 instructions the agent reads
├── references/
│   └── ontology-engine.md   guide for building your own project ontology engine
└── assets/
    ├── AGENTS.md            rules installed at the repository root
    ├── CLAUDE.md            one-line pointer to AGENTS.md
    ├── playbook/
    │   ├── PLAYBOOK.md      overview, constraints, current state, next actions
    │   ├── TASKS.md         task ledger with verification evidence
    │   ├── DECISIONS.md     decisions and their reasons
    │   ├── GLOSSARY.md      terms, synonyms, relationships, sources
    │   └── WORKLOG.md       one line per completed step
    └── ontology/
        └── schema.json      starter schema for the optional ontology engine
```

## Optional: your own ontology engine

The glossary is enough for many projects. When it is not, the skill guides your team through building a small ontology engine inside your own repository: a structured map of components, rules, decisions, incidents and how they relate, with a command that briefs the agent on what it must know before a task.

The package contains the design guide and a starter schema, not the engine. The engine's code is written by your team with the agent, in your project's language, with no added dependencies, and reviewed like any other code you own. You can stop at any stage; each one is useful alone.

Every file is human-readable. Review them before adopting, the same way you would review any document that guides how work is done.

## Installing

Use whichever fits your environment.

- **As a skill.** Place the `playbook-lite` folder where your agent reads skills (for Claude Code, `.claude/skills/` in the repository or `~/.claude/skills/` for your user), or upload `playbook-lite.skill` where you manage skills. Then ask the agent to "set up the playbook in this repository".
- **Without any skill support.** Copy the contents of `assets/` into the root of your repository by hand and fill in `playbook/PLAYBOOK.md`. Most AI coding tools read `AGENTS.md` from the repository root on their own, so the loop applies from the next session. The skill adds guided setup and handoff; the rules themselves live in your repository either way.

## After setup

1. Review `AGENTS.md`, especially the two sections marked **Adjust for your organization** (test commands; deploy and cleanup policy). The defaults are conservative: the agent stops at a pull request and deletes nothing it did not create.
2. Replace the `TODO` fields in `playbook/PLAYBOOK.md`.
3. Commit through your normal review. Ledger edits then travel in the same pull request as the code they describe.

## Ground rules for the ledger

- No secrets, credentials, personal data or customer data in any of these files.
- The files are the single source of truth. If it was not written down, it was not recorded.
- History is not rewritten. Superseded entries are marked, not deleted.
- Changes to the ledger go through the same review as code.
