# Advisor briefs

Send each chosen advisor this shared frame plus its own question. Fill the angle brackets. Keep the message short: point at files rather than pasting them. Apply the skill's Redact rules to everything you write here: no secret reaches the brief or the drafts file.

## Shared frame

```
You are the <Advisor> on a bug fix review. You are advising, not deciding: the lead owns the fix.

Drafts file (read it, do not edit it): <absolute path to the drafts file outside the repo>
Project root: <path>
Disposable copy for running code: <absolute path, made per the recipe below>

Your question: <the advisor's question, below>

Rules:
- Read-only. Do not edit, create or delete any file in the project root, run installs, or touch its git state. The one exception: you may run the regression test or loop command inside the disposable copy above, and nowhere else.
- When you run code, report the exact command and its output (redacted: write <REDACTED> for any secret).
- Report at most three findings, the ones that would most change the fix. Fewer is fine. "No findings" is a valid, useful answer.
- Each finding is concrete: a real command and its output, a symptom with where it was reported, or a caller with file:line, not a general worry.

Reply in exactly this shape:

1. Claim: <the fix, test or root-cause claim it affects>
   Evidence: <the command and its red or green output, the unexplained symptom, or the caller at file:line>
   Change: <what the lead should change>
```

## The disposable copy

The lead makes it before dispatch, so it holds the working-tree regression test but not the fix:

```
git add -N <new untracked test or loop files>
git worktree add --detach <scratch dir>/adversary HEAD
git diff HEAD -- <test files> <loop files> | git -C <scratch dir>/adversary apply
git reset -q -- <the files you added with -N>
```

`git add -N` makes untracked files show up in `git diff HEAD`, so a regression test in a new file, and an uncommitted Phase 1 harness, reach the copy. Check the copy holds the test and the loop before dispatch.

With no correct seam there is no test diff: the copy is HEAD alone, and the Adversary runs the Phase 1 loop command there. If the bug lives in uncommitted work that the fix sits on top of, diff the whole working tree (`git diff HEAD`, after the same `git add -N`), apply it to the copy, then reverse-apply only the fix there (`git -C <scratch dir>/adversary apply -R <fix.patch>`, where `fix.patch` is the diff of the fixed files saved before dispatch). Phase 6 removes it with `git worktree remove --force <scratch dir>/adversary`.

## Questions

**Adversary.** Prove the fix, not the story. In the disposable copy, with the fix reverted, run the regression test (or, when Phase 5 found no correct seam, the Phase 1 loop command): does it go red? Report the command and its red output, or that it stayed green. Does the stated root cause explain every symptom the user reported, or only the one the loop reproduces? Search for callers of each changed symbol: which other caller does the fix break?
