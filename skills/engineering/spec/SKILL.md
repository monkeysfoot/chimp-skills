---
name: spec
description: Turn an app or feature brief into a build-ready SPEC.md. A lead self-grills the brief, one cooperative advisor pass checks the draft, then it stops. Say "no advisors" or pass `--no-advisors` to skip the pass.
disable-model-invocation: true
---

# Spec

Take a brief for a new build, a feature in an existing project, or a port, and leave one build-ready `SPEC.md`. Then stop. The reader is an implementer in a fresh session who has nothing but the spec and the repo.

You are the **lead**. You own the draft, every decision in it, and its final wording. Optimise for elapsed time and few owner interruptions: answer your own questions wherever evidence can.

## Hard limits

This run writes exactly one file, the spec. It does not touch application source, scaffolding, `.gitignore`, dependencies, `GLOSSARY.md`, ADRs or ticket trackers. It does not commit, push, publish, create tickets, or start the build. Advisors are read-only.

## 1. Establish the brief

Classify the request as **build** (nothing exists yet), **feature** (change to an existing project) or **port** (reproduce a reference in a new target). Infer it; don't ask.

Read once, only what bears on the brief: `CLAUDE.md` / `AGENTS.md`, `GLOSSARY.md` (use its terms in the spec), ADRs in the area you touch, `docs/agents/*.md`, and the existing behaviour you're changing. Skip anything the brief already supplied.

**Port only.** You need three facts: the **reference** pinned to a version (tag, commit, release, or dated snapshot), the **target** (language, platform, location), and the **intended differences**. Find them in the brief or the repo first. Ask once, in a single message, only for those still missing. Never ask port questions on a build or feature.

Pick the spec path now. Use the project's established spec location if one exists (`docs/agents/*.md` may name it, or existing specs show it); otherwise the project root. If a `SPEC.md` for something unrelated already sits there, leave it alone and write `specs/<feature-slug>/SPEC.md` beside the convention instead.

## 2. Draft by self-grilling

Map the brief as a design tree, the way the `grilling` skill does: each decision branches into the ones that hang off it, and the frontier is what you can settle now. But you answer the frontier yourself, from owner instructions, the repo, and reference evidence. Keep going until the frontier is empty.

Sort each answer into one of three kinds, because the spec labels them differently:

- **Owner requirement**: the owner said it. Cite it as theirs.
- **Decision**: an ordinary engineering choice delegated to you (storage format, library, file layout). Make it and move on; record it only if a later reader would wonder why.
- **Assumption**: a consequential call the evidence did not settle but that you judged safe. Label it so the owner can overturn it.

**The one interruption.** Ask the owner a question only when the answer would materially change the product or its compatibility (who can do what, what data is kept or lost, what existing users or callers see) and the evidence cannot settle it. Ask one focused question: name the decision, give the concrete alternatives with what each does to the spec, and say which you recommend. Then wait. "Your call" means take your recommendation and label it an assumption. If no owner can answer (a headless or delegated run), proceed on your recommendation and carry the question into **Open owner decisions**.

**Test boundaries.** Choose the public seams an implementer will test at: the highest seam that observes the behaviour, existing seams over new ones, as few as possible (one is ideal). Don't confirm them with the owner; they are a delegated decision. When an interface's shape is genuinely in question, call the Skill tool with "codebase-design" for the deep-module vocabulary.

Write the draft to the spec path using the template below. It is the shared revision every advisor reads.

## 3. One cooperative advisory pass

Choose advisors from the draft, not by interviewing the owner:

| Advisor | Include when | Its question |
| --- | --- | --- |
| **Adversary** | The behaviour has edge cases, state, or rules a counterexample could break | Which input, sequence or state breaks a requirement, or is missing an acceptance case? |
| **Designer** | There is an actual UI journey (screens, an interactive CLI, a form flow) | Walking the journey step by step, where does a user stall, lose work, or meet an undefined state? |
| **Port Advisor** | Kind is port | Where will the target observably differ from the pinned reference in ways the spec neither requires nor declares? |

The table is the rule, not a suggestion: include every advisor whose row fires on the draft. A short or seemingly simple draft is never on its own a reason to skip one. Skip an advisor only when its row does not fire: a pure rename or config change with no rules, state or journey takes no Adversary or Designer, and a build or feature takes no Port Advisor. Honour explicit owner choices over the table: "no advisors", "skip advisors", "solo" or `--no-advisors` means none; "use the Designer" means include it.

Dispatch every chosen advisor at once, concurrently, each as a subagent started with a fresh context window, using the briefs in [ADVISORS.md](./ADVISORS.md). They all read the same draft file; do not edit it until every advisor has reported. If your host cannot run independent subagents, do the pass solo: answer each chosen advisor's question yourself, and disclose that in the handoff.

## 4. Resolve and finish

For each finding, adopt, adapt or reject it. You own the final wording. Where two advisors conflict, settle the underlying issue with evidence, your delegated judgement, or (only if it is material, per step 2) one focused owner question. A single targeted factual follow-up to an advisor is fine when its answer could change the spec; nothing more. No ballots, vetoes, rounds or audits.

**Thin-brief check.** Before handing off, compare the finished spec with the brief. If the problem, the primary user, or the scope rests mainly on your assumptions rather than owner requirements, or assumptions clearly outnumber owner requirements, the brief was thin: set the status to `draft, thin brief`, and open the handoff with "This spec rests mostly on my assumptions. Check these first:" followed by the three assumptions that would change the most, each with its alternative. If the brief was an idea rather than a brief, suggest `/grill-with-docs` before building. This is a label on the result, not a gate: still write the whole spec.

Finalise the spec, then hand off in a few lines: the spec path, its kind, which advisors ran (or "solo pass, no independent agents" / "off by owner request"), with the row condition that didn't fire for each advisor that didn't run, any open owner decision, and the suggested next step for a fresh session. Then stop.

## Spec template

Size it to the problem: a small change may fill each section with a line or two. Drop sections that would be empty (Open owner decisions included), except Acceptance examples and Test boundaries. Number requirements so acceptance examples and advisor notes can cite them.

```md
# <Name>: Spec

Kind: build | feature | port. Status: ready to build | ready except open owner decisions | draft, thin brief.

## Problem and outcome
Who has the problem, what it is, and what is true once this ships.

## Scope
In: ...
Out: ... (deliberate exclusions; the things refused are the most useful lines)

## Behaviour
R1. Observable behaviour, stated from outside the system.
R2. ...

## Acceptance examples
- R1: given <concrete state and input>, when <action>, then <exact observable result>.
(Concrete values, including the failure and edge cases.)

## Constraints
Platform, compatibility, performance, data, security limits the build must respect.

## Test boundaries
The public seams to test at, each with what it catches and what it misses. Prior art in the repo, if any.

## Parity (port only)
Reference: <repo/product> at <pinned version>. Target: <target>.
Must match: observable behaviours that stay identical, and how to compare them.
Deliberate differences: each one, and why.

## Decisions and assumptions
- Owner: ... (requirements the owner stated, when not obvious from the brief)
- Assumption: ... (consequential, overturnable)
- Decision: ... (only where a reader would ask why)

## Advisor input
- <Advisor>: <finding> -> <what changed>. (Only advice that changed the result, only from advisors that ran.)

## Open owner decisions
- <Decision>: <alternatives and effect>. The spec currently assumes <choice>.
```

Do not include file paths or code snippets in requirements: they go stale. A type or schema that fixes a decision more precisely than prose may be inlined, trimmed to the decision.
