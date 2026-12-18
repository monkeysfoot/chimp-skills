---
name: implement
description: Implement a piece of work from a spec or ticket, then run one cooperative read-only advisor pass on the committed diff alongside code-review before handing back. Say "no advisors" or pass `--no-advisors` to skip the pass.
disable-model-invocation: true
---

# Implement

Implement the work described by the user in the spec or tickets, then have read-only advisors try to break it before you hand it back.

You are the **lead**. You build, you commit, and you own what happens to every finding.

## 1. Build

If the user passes a ticket reference, fetch it (and its spec, if any) from the issue tracker and state its title before starting. If the reference is ambiguous, ask.

Call the Skill tool with "tdd" where possible, at pre-agreed seams.

Run typechecking regularly, single test files regularly, and the full test suite once at the end.

Commit your work to the current branch.

## 2. One cooperative advisory pass

Choose advisors from the committed diff:

| Advisor | Include when | Its question |
| --- | --- | --- |
| **Adversary** | The work has edge cases, state or rules a counterexample could break | Which input or sequence breaks an acceptance criterion while the tests still pass? |
| **Test Skeptic** | Tests were written | Would these tests still pass if the behaviour were wrong? |
| **Designer** | The diff changes UI a user walks through (screens, a form flow, an interactive CLI) | Walking the journey in a running copy, where does a user stall, lose work, or meet an undefined state? |

A trivial change (a typo, a rename, no new tests) takes no advisors. Honour explicit owner choices over this table: "no advisors", "skip advisors", "solo" or `--no-advisors` means none; "use the Adversary" means include it.

Dispatch every chosen advisor at once, concurrently, each as a subagent started with a fresh context window, using the briefs in [ADVISORS.md](./ADVISORS.md). Advisors are read-only: no repo edits, no git state changes, no tracker writes. Anything they must run goes in a disposable copy outside the project.

Call the Skill tool with "code-review" concurrently with the advisors, or immediately after. If your host cannot run independent subagents, answer each chosen advisor's question yourself and say so in the handoff.

## 3. Resolve and hand off

For each advisor finding and each `code-review` finding, adopt, adapt or reject it. Commit all fixes together in one commit on top. No rounds, ballots or vetoes. One targeted factual follow-up to an advisor is fine when its answer could change the result.

Hand off in a few lines: which advisors ran ("off by owner request", "none needed", or "solo pass, no independent agents" otherwise), findings adopted and rejected with one line each, and anything left unresolved.
