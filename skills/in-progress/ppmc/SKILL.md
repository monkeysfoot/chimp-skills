---
name: ppmc
description: Push the branch, open or reuse a PR, wait for CI, merge, and clean up. Use only when the user's message is literally `ppmc` or `/ppmc`; never start it on paraphrases such as "ship it", "merge it" or "wrap up".
---

Run the end-of-work routine in order. Each step completes before the next starts.

## 1. Preconditions

- `git status --porcelain` must be empty. With any staged, unstaged or untracked change, tell the user the tree is dirty and end here.
- On `main`: create a branch named after the change (from the commits ahead of `origin/main`), check it out, and continue.
- Run `git fetch origin` then `git rev-list --count origin/main..HEAD`. At zero, report "nothing to ship" and end here.

## 2. Push

`git push -u origin <branch>`.

## 3. PR

Look for an open PR for the branch (`gh pr list --head <branch> --state open`). Reuse it when one exists. Otherwise call the Skill tool with "pr" and follow it to write the body, including `Closes #N` for each issue the work closes, then `gh pr create`.

## 4. Wait for CI

`gh pr checks <pr> --watch --fail-fast` under a 30 minute timeout. With no checks configured, continue. CI is done when every check has passed.

## 5. Merge

`gh pr merge <pr> --merge --delete-branch`.

## 6. Clean up

1. If the work was in a worktree, move to the main checkout and `git worktree remove <path>`.
2. `git checkout main && git pull`.
3. `git branch -d <branch>`.
4. `git fetch --prune`.

Cleanup is done when the local branch, the remote branch and any worktree are gone and `main` matches `origin/main`. Report the PR URL and the merge commit.

## Blockers

Stop at the first blocker, leave the branch and PR exactly as they are, and report what blocked it:

- a CI check fails
- CI passes the 30 minute timeout
- the PR conflicts with `main`
- branch protection blocks the merge (a required review, for example)

Resolving a blocker is the user's call. Hand it back without rebasing, merging `main` in, using `--admin`, or retrying.
