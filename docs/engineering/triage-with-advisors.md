> **Archived.** This skill was removed in v2.0.0 and folded into [triage](https://aihero.dev/skills-triage), which now runs the same advisor pass by default (say "no advisors" or pass `--no-advisors` to skip it). The page stays up for reference.

## What it does

`triage-with-advisors` triages a batch of incoming issues (and external PRs, when your tracker config counts them) and gives each one category role, one state role, and its outcome: an agent brief, specific questions for the reporter, or a closing reason. A single **lead** decides every item it's allowed to decide, then you approve the whole batch once. Nothing reaches the tracker before that approval.

Between the drafts and your approval, the lead runs one **cooperative advisory pass**. A Reproducer re-checks the claims, an Adversary attacks the agent briefs, and a Precedent Advisor checks for work that's already built, filed or rejected. They are read-only, run at the same time, and cover the whole batch in at most three agents.

## When to reach for it

You invoke this by typing `/triage-with-advisors`, and the agent won't reach for it on its own.

Reach for it when the queue is long and you want one decision point instead of one per issue. To walk items one at a time with a recommendation and a wait at each, use [triage](https://aihero.dev/skills-triage). Like `triage`, it's only for issues you didn't create.

```txt
/triage-with-advisors everything that needs attention
/triage-with-advisors #41 #42 #57 solo
/triage-with-advisors the five oldest unlabelled issues, apply
```

`solo` skips advisors. Otherwise the advisors run whenever their trigger fires, even on a single issue. `apply` pre-approves everything the lead may decide; owner decisions are still put to you.

## Prerequisites

[setup-chimp-skills](https://aihero.dev/skills-setup-matt-pocock-skills) must have configured the issue tracker and the triage-label mapping. A local `.scratch/` tracker works with no extra setup.

## Delegated versus reserved

The lead decides categories, reproductions, agent briefs, reporter questions, duplicates, and closing as already implemented. Product direction stays with you: rejecting or accepting an enhancement, reconsidering something in `.out-of-scope/`, and conflicting labels. Those come back as **owner decisions** at the end of the batch, each with a recommendation, so one "yes" can settle them all.

Anything only the reporter knows becomes a `needs-info` question to the reporter, not a question to you.

## Common questions

**Does it fix the bugs it reproduces?**
No. It writes labels, comments, closes, and `.out-of-scope/` entries, and nothing else. Reproductions run in a disposable copy, never your working tree.

**Does it commit the `.out-of-scope/` entries it writes?**
No. It never commits or pushes. On a GitHub or GitLab tracker, the approval summary warns you up front, and the final report lists the files to commit, because the closing comment links a file whose new entry isn't on the default branch until you push it.

**What happens in a headless run?**
It drafts and reports the batch and applies nothing, unless you said `apply` when invoking it; then it applies the items the lead may decide and leaves owner decisions in the report.

**Why are AGENT-BRIEF.md and OUT-OF-SCOPE.md copies of triage's?**
`triage` is user-invoked, so no other skill can reach it, and a cross-folder link would break a single-skill install. The copies are credited and pinned to the upstream revision.

## It's working if

- You're asked once per batch, not once per issue.
- Every reproduction verdict names a code path or a command and its output.
- Owner decisions are only product calls, never things the agent or reporter could answer.
- Before approval, `git status` and the tracker are unchanged.

## Where it fits

```txt
triage-with-advisors → implement (per ready-for-agent issue) → code-review
```

It's an on-ramp to the main flow, the batch counterpart of [triage](https://aihero.dev/skills-triage) and the tracker-side companion of [spec-with-advisors](https://aihero.dev/skills-spec-with-advisors). When you're unsure which fits, [ask-chimp](https://aihero.dev/skills-ask-chimp) routes you.
