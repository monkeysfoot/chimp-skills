# triage: restore one-at-a-time mode alongside the batch flow

Labels: enhancement, ready-for-human

When the `-with-advisors` skills were folded into their bases (advisor pass on by default, [ADR 0003](../../../.agents/adr/0003-advisor-pass-on-by-default.md)), `triage` became the batch flow from `triage-with-advisors`: the lead decides every item, one advisor pass checks the drafts, and the owner approves once. Only the quick state override ("move #42 to ready-for-agent") came across from the old `triage`. The owner wants the rest back.

What was lost:

- **Walking one item at a time**: gather context, recommend category and state with reasoning, then wait for the maintainer's direction before acting.
- **Grilling an under-specified item**: call `grilling` and `domain-modeling`, sharpening terms and updating `GLOSSARY.md` and ADRs inline. The batch flow's hard limits currently forbid glossary and ADR edits.
- **Resuming a previous session** from prior triage notes, presenting an updated picture first.

Open design questions:

- How does the skill choose between modes? For example, "let's look at #42" walks interactively, while "everything that needs attention" runs the batch.
- Does the advisor pass also run in the one-at-a-time mode, and where (before the recommendation, or before applying)?
- How do the batch flow's hard limits apply when grilling edits `GLOSSARY.md` and ADRs?

The old flow is in git history: `skills/engineering/triage/SKILL.md` at commit 30c207a.
