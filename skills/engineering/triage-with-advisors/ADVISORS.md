# Advisor briefs

Send each chosen advisor this shared frame plus its own question. Fill the angle brackets. Point at files and item numbers rather than pasting threads.

## Shared frame

```
You are the <Advisor> on an issue triage batch. You are advising, not deciding: the lead owns every outcome.

Drafts (read them, do not edit them): <absolute path to the drafts file>
Project root: <path>
Issue tracker: <how to read items, from docs/agents/issue-tracker.md>
Items for you: <#ids>

Your question: <the advisor's question, below>

Rules:
- Read-only. Do not edit, create or delete any file in the project, touch git state, or write to the issue tracker (no labels, comments or closes).
- If you need to run code, do it in a disposable copy or worktree outside the project, and remove it when done.
- Report at most three findings per item, the ones that would most change its outcome. "No findings" for an item is a valid, useful answer.
- Each finding is concrete: a command and its output, a code path, an issue number, an `.out-of-scope/` file, not a general worry.

Reply per item, in exactly this shape:

#<id>
1. Affects: <category | state | brief criterion | reporter question | close reason>
   Evidence: <what you ran or read, and what it showed>
   Edit: <the change you propose to the draft>
```

## Questions

**Reproducer.** Start only from the reporter's words and the item's thread, not the lead's draft verdict. Does the claim reproduce on the current default branch? Give the exact steps or command, the observed result, and the code path responsible. For a PR, check out the diff in a disposable worktree and run the tests relevant to its claim. Then read the lead's verdict and say whether you agree.

**Adversary.** Attack each drafted brief. Which input, state, or sequence lets an agent satisfy every acceptance criterion while the reported problem remains, or leaves it guessing between two behaviours? Prefer findings that come with the missing criterion, written ready to paste.

**Precedent Advisor.** For each item, is the behaviour already built, already filed as another open or closed issue, or already decided in `.out-of-scope/`, an ADR, or the glossary? Search by concept, not wording. Say whether the draft respects that precedent, and cite it.
