---
name: repo-status
description: "Quick read-only summary of a git repo's state in ten lines or fewer: branch, sync with its remote, uncommitted and untracked files, stashes, leftover branches. Use when the user asks 'repo clean?', 'repo status', 'where am I', or wants a glance at the repo before switching work."
---

# Repo status

A glance, not an audit. Report what is there and change nothing: no commits, no deletes, no pulls. Fetching is the one exception, because sync status is meaningless against a stale remote.

## Gather

Run these from the repo root, in one batch where the harness allows:

1. `git fetch --prune --quiet <remote>`, where `<remote>` is the user's own remote: the one the current branch tracks, else `origin`. A fork's `upstream` remote belongs to someone else, so leave it out of fetching and of every remote count below. If it fails (offline, no auth), carry on and say the remote state may be stale.
2. `git status -sb`: branch, upstream, ahead/behind, staged, modified, untracked.
3. `git stash list`.
4. `git branch -vv`, plus `git branch --merged <default>` and `git branch -r --merged <default> --list '<remote>/*'`, where `<default>` is that remote's default branch (`git symbolic-ref refs/remotes/<remote>/HEAD`, else `main` or `master`).
5. `git worktree list`.
6. A merge, rebase, cherry-pick or bisect in progress (the `.git/` marker files, or what `git status` reports).

## Leftovers

A branch is **leftover** when it is safe to delete and nothing needs it:

- a local branch fully merged into the default branch (never the current or default branch itself);
- a local branch whose upstream is `[gone]`;
- a branch on `<remote>` fully merged into the default branch (never the default branch itself or `<remote>/HEAD`).

An unmerged branch with no upstream is **unpushed**, not leftover: report it separately, since deleting it would lose work.

## Report

Ten lines at most. First line is the verdict: **clean** (nothing below needs attention) or **not clean**, with the reason in a few words. Then one line each, only for what is present, with counts and up to three names:

```
Not clean: 2 modified files, 1 leftover branch
Branch: feature-x, 1 ahead / 0 behind origin/feature-x
Modified: src/app.ts, README.md
Stashes: 1 (stash@{0}: WIP on main)
Leftover branches: old-spike (merged into main)
Worktrees: ../app-hotfix (hotfix)
```

A clean repo is two lines: the verdict and the branch. Close with one offer when there is something to act on (delete leftovers, push, drop a stash) and take no action until the user answers.
