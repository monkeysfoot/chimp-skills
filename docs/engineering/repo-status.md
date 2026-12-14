## What it does

`repo-status` answers "is this repo clean?" in ten lines or fewer. It reports the current branch and how it sits against its remote, any modified, staged or untracked files, stashes, worktrees, an operation left half-done (a merge or rebase), and **leftover** branches that are safe to delete.

It only reads. It fetches so the ahead/behind count is current, but it never commits, pulls, deletes or drops anything. When there is something to tidy, it ends with one offer and waits for your answer.

## When to reach for it

Type `/repo-status`, or the [agent](https://www.aihero.dev/ai-coding-dictionary/agent) reaches for it automatically when you ask "repo clean?" or "where am I?".

| Your situation | Reach for |
| --- | --- |
| A quick glance before switching tasks, starting work or ending a session | `repo-status` |
| You want the changes reviewed, not just listed | [code-review](https://aihero.dev/skills-code-review) |
| You are moving work to a new session or directory | [handoff](https://aihero.dev/skills-handoff) |

## Leftover versus unpushed

The leading idea is the **leftover** branch: one that is fully merged into the default branch, or whose remote branch is gone, so deleting it loses nothing. A branch that has never been pushed and isn't merged is **unpushed** instead, and the report keeps the two apart. One is clutter and the other is work that exists on only one machine.

## Common questions

**Will it clean up the leftover branches for me?**

Not on its own. It lists them and offers to delete them, and nothing happens until you say yes. A status check that quietly deletes branches stops being one you can run without thinking.

## It's working if

- A clean repo comes back as two lines: the verdict and the branch.
- The first line tells you whether anything needs attention, without reading the rest.
- Nothing in the repo changes after it runs, except what `git fetch` brings in.

## Where it fits

A **reach-for-it-anytime standalone**: it belongs to no chain, and it's most useful at the edges of one, before you start work and after you finish. [ask-chimp](https://aihero.dev/skills-ask-matt) routes across the whole set.
