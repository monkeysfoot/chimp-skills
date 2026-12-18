> **Archived.** This skill was removed in v2.0.0 and folded into [implement-spec](https://aihero.dev/skills-implement-spec), which now runs the same advisor pass by default (say "no advisors" or pass `--no-advisors` to skip it). The page stays up for reference.

## What it does

`implement-spec-with-advisors` is [implement-spec](https://aihero.dev/skills-implement-spec) with one extra step. It builds the whole spec on one **integration branch** with an implementer [subagent](https://www.aihero.dev/ai-coding-dictionary/subagent) per ticket, then, once every ticket is merged, runs one concurrent advisory pass alongside the final [code-review](https://aihero.dev/skills-code-review). The pull request is marked ready, or the tickets closed, only after the fixes are merged.

The advisory pass runs once on the integration branch, never per ticket, because the failures it hunts for are the ones no single ticket's tests cover. An **Adversary** looks for cross-ticket behaviour and spec acceptance examples that fail end to end. A **Coverage Advisor** maps each requirement and acceptance example to merged code and a test, and flags tickets closed while their requirement is unmet or untested. A **Designer** joins when the spec has a UI journey: it walks the journey end to end on the integration branch. All are read-only and start with a fresh [context window](https://www.aihero.dev/ai-coding-dictionary/context-window).

## When to reach for it

You invoke this by typing `/implement-spec-with-advisors`, and the agent won't reach for it on its own.

Reach for it when tickets feed each other and you want the seams between them tested. For the plain flow, use [implement-spec](https://aihero.dev/skills-implement-spec). For one piece of work, use [implement-with-advisors](https://aihero.dev/skills-implement-with-advisors).

| Spec shape | Advisors |
| --- | --- |
| One ticket | None |
| Tickets whose outputs feed each other | Adversary |
| Numbered requirements or acceptance examples | Coverage Advisor |
| A UI journey | Designer |
| You say `solo` | None; handoff says "solo by owner request" |

## Prerequisites

[setup-chimp-skills](https://aihero.dev/skills-setup-matt-pocock-skills) must have configured the issue tracker.

## One pass, then the lead decides

The leading idea is the _counterexample_: each advisor reports at most three concrete findings (Affects, Evidence, Proposed fix). The lead adopts, adapts or rejects each; all adopted fixes, together with the `code-review` fixes, go through one fresh implementer subagent. No rounds, ballots or vetoes.

## Common questions

**Why does it restate implement-spec instead of calling it?**
Both are user-invoked, and user-invoked skills cannot call each other.

**Why one pass and not one per ticket?**
Per-ticket passes see what a ticket's own tests already cover. The gaps live between tickets.

**Can advisors touch the branch or the tracker?**
No. They are read-only, and anything they must run goes in a disposable worktree outside the project.

## It's working if

- Exactly one Adversary is dispatched on the integration branch, not one per ticket.
- The handoff names which advisors ran and gives a line per finding adopted or rejected.
- The PR leaves draft only after the fix merge.

## Where it fits

```txt
grill-with-docs → to-spec → to-tickets → implement-spec-with-advisors
```

It is a drop-in for [implement-spec](https://aihero.dev/skills-implement-spec) and the spec-level sibling of [implement-with-advisors](https://aihero.dev/skills-implement-with-advisors). [ask-chimp](https://aihero.dev/skills-ask-chimp) routes you when unsure.
