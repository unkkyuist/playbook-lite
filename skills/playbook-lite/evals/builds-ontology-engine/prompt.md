---
tags: [skill-creator]
max_turns: 60
timeout_seconds: 1800
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

our glossary isn't cutting it anymore. I want us to build our own ontology for this repo so the agent gets told what matters before it touches anything. I can't answer questions right now so here's what you'd probably ask: (1) people keep editing the zone table without finance sign-off, and keep forgetting the free shipping threshold is inclusive. (2) main things are the rates module, the zone table and the CLI. (3) knowledge lives in docs/architecture.md, docs/runbook.md, CHANGELOG.md and the playbook ledger. (4) the package version and the zone rates are what change. (5) before changing zone rates: finance sign-off and the full test suite. Python standard library only, no new dependencies. Get us as far as a working lint and a first version of a command that briefs the agent for a task, and show me the brief for 'change the zone C rate'.
