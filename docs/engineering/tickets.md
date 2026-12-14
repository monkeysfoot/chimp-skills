## What it does

`tickets` lists the issues on your tracker as a table: number, title, a ✓ when it is closed, and status, with a two-line description under each row. Plain `/tickets` shows open issues, newest first. Whatever you type after it is the filter, in your own words: `/tickets closed`, `/tickets bug`, `/tickets mine ready-for-agent`, `/tickets #12 #15`, `/tickets login`.

The description is written, not cut off. The [agent](https://www.aihero.dev/ai-coding-dictionary/agent) reads each issue's body and says in one or two lines what it is about, skipping template headings and disclaimers. You can scan the list and know what each issue is without opening it.

## When to reach for it

Type `/tickets`, or the agent reaches for it automatically when you ask to see or filter issues ("what's open?", "show the bugs").

| Your situation | Reach for |
| --- | --- |
| You want to see what's on the tracker | `tickets` |
| You want to turn a plan or spec into new issues | [to-tickets](https://aihero.dev/skills-to-tickets) |
| You want to move issues through triage states | [triage](https://aihero.dev/skills-triage) |

## Prerequisites

An issue tracker. It reads the one [setup-chimp-skills](https://aihero.dev/skills-setup-chimp-skills) configured: GitHub through `gh`, GitLab, or local Markdown files under `.scratch/`. With no configuration it uses GitHub if the repo has a GitHub remote.

## Status is the triage state

The **Status** column shows the issue's triage state (`needs-triage`, `ready-for-agent`, `wontfix` and the rest) first when it has one, followed by the issue's other labels, and falls back to open, closed or not planned when it has no labels. So `/tickets ready-for-agent` gives you the queue an agent can pick up from, and the status column tells you at a glance how far each issue has got. A closed issue also gets a ✓ in the **Closed** column, which sorts out the finished ones in `/tickets all`.

## Common questions

**Why did it show someone else's issues?**

In a fork, `gh` can resolve to the parent repository rather than yours, especially once you add an `upstream` remote. The skill checks which repo `gh` points at and passes your own repo explicitly when they differ. To fix it for every tool, run `gh repo set-default <owner>/<repo>` once in the clone.

## It's working if

- You can tell what each issue is about from its two description lines, without opening it.
- What you typed after `/tickets` is reflected in the count line under the table.
- The tracker looks the same after it runs: no new labels, comments or closes.

## Where it fits

A **reach-for-it-anytime standalone** that reads the tracker the main flow writes to. [to-tickets](https://aihero.dev/skills-to-tickets) and [triage](https://aihero.dev/skills-triage) put issues there; `tickets` shows you where they stand, and [implement](https://aihero.dev/skills-implement) picks one up. [ask-chimp](https://aihero.dev/skills-ask-matt) routes across the whole set.
