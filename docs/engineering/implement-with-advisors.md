> **Archived.** This skill was removed in v2.0.0 and folded into [implement](https://aihero.dev/skills-implement), which now runs the same advisor pass by default (say "no advisors" or pass `--no-advisors` to skip it). The page stays up for reference.

## What it does

`implement-with-advisors` is [implement](https://aihero.dev/skills-implement) with one extra step: after the work is committed, read-only advisors try to break it before you get it back. It builds test-first with [tdd](https://aihero.dev/skills-tdd), runs the full suite once, and commits, then runs one concurrent advisory pass alongside [code-review](https://aihero.dev/skills-code-review).

The advisors are read-only [subagents](https://www.aihero.dev/ai-coding-dictionary/subagent), each started with a fresh [context window](https://www.aihero.dev/ai-coding-dictionary/context-window). An **Adversary** hunts for an input or sequence that breaks an acceptance criterion while the tests still pass. A **Test Skeptic** asks whether the tests would still pass if the behaviour were wrong. A **Designer** joins when the diff changes UI: it runs the app in a disposable copy and walks the journey for stalls, lost work and undefined states. The lead adopts, adapts or rejects each finding, and fixes everything in one commit on top.

## When to reach for it

You invoke this by typing `/implement-with-advisors`, and the agent won't reach for it on its own.

Reach for it when the work has edge cases, state or rules, or when you're suspicious of the tests. For plain build-and-review, use [implement](https://aihero.dev/skills-implement). For a whole spec on one branch, use [implement-spec-with-advisors](https://aihero.dev/skills-implement-spec-with-advisors).

```txt
/implement-with-advisors #42
/implement-with-advisors #42 solo
/implement-with-advisors #42 use the Adversary
```

| You say | What happens |
| --- | --- |
| `solo` | No advisors; handoff says "solo by owner request" |
| `use the Adversary` | The Adversary runs even if the lead would skip it |
| `use the Designer` | The Designer runs even if the diff looks UI-light |
| nothing | The lead picks from the diff; a trivial change takes none |

## Prerequisites

[setup-chimp-skills](https://aihero.dev/skills-setup-matt-pocock-skills) must have configured the issue tracker if you pass a ticket reference.

## One pass, then the lead decides

The leading idea is a _counterexample_: a concrete failing input, an uncovered requirement or a code path, never a general worry. Each advisor reports at most three findings in a fixed shape (Affects, Evidence, Proposed fix), and "no findings" is a valid answer. There are no rounds, ballots or vetoes.

## Common questions

**Does it replace code-review?**
No. `code-review` still runs, concurrently with or right after the advisors. The advisors add the counterexample-seeking angle it lacks, and both sets of findings land in one fix commit.

**Can advisors change my code?**
No. They are read-only. Anything they must run goes in a disposable copy outside the project, removed afterward.

**What if my host can't run subagents?**
The lead answers each advisor's question itself and says so in the handoff.

## It's working if

- The handoff names which advisors ran, or says "solo" or "none needed".
- Every adopted or rejected finding has a one-line reason.
- Findings come with a failing command and its output, not opinions.
- There is one fix commit on top of your work, not several.

## Where it fits

```txt
grill-with-docs → to-spec → to-tickets → implement-with-advisors → retro
```

It is a drop-in for [implement](https://aihero.dev/skills-implement) and a sibling of [spec-with-advisors](https://aihero.dev/skills-spec-with-advisors). When you're unsure which fits, [ask-chimp](https://aihero.dev/skills-ask-chimp) routes you.
