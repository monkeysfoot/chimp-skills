---
name: ppmc
description: Push the branch, open or reuse a PR, wait for CI, merge, and clean up. Use only when the user's message is literally `ppmc` or `/ppmc`; never start it on paraphrases such as "ship it", "merge it" or "wrap up".
---

Run the end-of-work routine in order. Each step completes before the next starts.

## 1. Preconditions

- `git status --porcelain` must be empty. With any staged, unstaged or untracked change, tell the user the tree is dirty and end here.
- Run `git fetch origin` then `git rev-list --count origin/main..HEAD`. At zero, report "nothing to ship" and end here, before creating any branch.
- On `main`: create a branch named after the change (from the commits ahead of `origin/main`), check it out, and continue.

## 2. Push

`git push -u origin <branch>`.

## 3. PR

Look for an open PR for the branch (`gh pr list --head <branch> --state open`). Reuse it when one exists. Otherwise call the Skill tool with "pr" and follow it to write the body, including `Closes #N` for each issue the work closes, then `gh pr create`.

## 4. Wait for CI

Run `timeout 1800 gh pr checks <pr> --watch --fail-fast` (30 minutes), in the background or with a tool timeout longer than 30 minutes so the harness does not cut it short.

- Exit 0: every check passed. Continue.
- "no checks reported" in the output: the repo has no CI. Continue.
- Exit 124: the timeout ran out. That is a blocker.
- Any other non-zero exit: a check failed. That is a blocker.

## 5. Merge

Run `gh pr view <pr> --json mergeable,mergeStateStatus`. `mergeable` of `CONFLICTING` is the conflict blocker. `UNKNOWN` means GitHub is still computing: wait a few seconds and ask again.

Then `gh pr merge <pr> --merge`. Branch deletion happens in cleanup, where it can be checked.

## 6. Clean up

1. If the work was in a worktree, `cd` to the main checkout first, then `git worktree remove <path>`.
2. `git push origin --delete <branch>` (if GitHub already deleted it, the "remote ref does not exist" error is fine).
3. `git checkout main && git pull`.
4. `git branch -d <branch>`.
5. `git fetch --prune`.

Cleanup is done when the local branch, the remote branch and any worktree are gone and `main` matches `origin/main`. Report the PR URL and the merge commit.

## 7. Repo status

Call the Skill tool with "repo-status" and show its summary as the last thing the user sees.

## Blockers

Stop at the first blocker, leave the branch and PR exactly as they are, and report what blocked it:

- a CI check fails
- CI runs past the timeout in step 4
- the PR conflicts with `main`
- branch protection blocks the merge (a required review, for example)

Resolving a blocker is the user's call. Hand it back without rebasing, merging `main` in, using `--admin`, or retrying.
