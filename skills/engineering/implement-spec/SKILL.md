---
name: implement-spec
description: Implement a spec and its tickets on one integration branch, then run one cooperative read-only advisor pass alongside the final code-review before handing back. Say "no advisors" or pass `--no-advisors` to skip the pass.
disable-model-invocation: true
---

# Implement Spec

You have been provided a spec. This spec should have tickets associated with it, describing how to implement the spec.

The issue tracker should have been provided to you. If not, tell the user to run `/setup-chimp-skills`.

The goal is the entire spec implemented on a single **integration branch**, with every ticket resolved the way the issue tracker closes work, after one advisory pass has tried to break the result.

You are the **lead**. The tickets are not a list of steps. They are a **task graph** with blocking relationships between them, so there is always a **frontier** of tickets ready to be grabbed.

Delegate all hands-on work, including debugging, to subagents, each started with a fresh context window.

Communication to and from subagents should be sparse. Communicate primarily through **context pointers**: to the spec, tickets, research notes, and previous commits. Don't duplicate information already available via pointers.

**Implementer subagents** should be run in the background where possible for maximum concurrency.

## Steps

1. Read the spec and tickets to understand the task graph.

2. (optional) Use an **exploration subagent** for any exploration the tickets need: relevant codebase files or external documentation. It saves markdown notes in a directory outside the repo, accessible by all future subagents, so implementers can focus on implementation.

3. Create the integration branch. If the issue tracker closes work through PRs, or the user asks for one, open a draft PR after the first merge in step 5 (a branch with no commits ahead of main can't open one), marked as closing the spec and tickets.

4. Use a fresh **implementer subagent** for each ticket, each in its own worktree on its own branch. Each implementer:
   - confirms its worktree is based on the integration branch before starting, and resets onto it if not;
   - calls the Skill tool with `tdd` to build the ticket;
   - merges the integration branch tip into its own branch before reporting done.

5. Once an implementer completes, merge its work to the integration branch with a **merger subagent**.

6. If this changes the frontier, kick off more implementers for the new tickets.

7. Once all tickets are merged, run the **one advisory pass** below on the integration branch, concurrently with the `code-review`.

8. Resolve the findings, merge the fixes, then close out (below).

9. Clean up all implementer worktrees, and any advisor worktrees.

## The advisory pass

Run once, never per ticket, after every ticket is merged. Choose advisors from the spec:

| Advisor | Include when | Its question |
| --- | --- | --- |
| **Adversary** | Behaviour spans tickets (one ticket's output feeds another) | Which cross-ticket behaviour has no single ticket's tests covering it, and which spec acceptance example fails end to end? |
| **Coverage Advisor** | The spec has numbered requirements or acceptance examples | Mapping each requirement and acceptance example to merged code and a test, which is unmet or untested, including tickets closed while their requirement is not met? |
| **Designer** | The spec has a UI journey (screens, a form flow, an interactive CLI) | Walking the journey end to end on the integration branch, where does a user stall, lose work, or meet an undefined state? |

Include each only when the spec has the matching surface. A one-ticket spec takes none. Honour explicit owner choices over this table: "no advisors", "skip advisors", "solo" or `--no-advisors` means none; "use the Adversary" means include it.

Dispatch every chosen advisor at once, concurrently, each as a subagent started with a fresh context window, using the briefs in [ADVISORS.md](./ADVISORS.md). Advisors are read-only: no repo edits, no git state changes, no tracker writes. Anything they must run goes in a disposable copy or worktree outside the project. Point them at the spec, tickets and commits rather than pasting them.

Call the Skill tool with `code-review` on the integration branch at the same time. If your host cannot run independent subagents, answer each chosen advisor's question yourself and say so in the handoff.

## Resolve and close out

For each advisor finding and each `code-review` finding, adopt, adapt or reject it. Fix everything adopted in a single fresh implementer subagent, merged to the integration branch by a merger subagent. No rounds, ballots or vetoes. One targeted factual follow-up to an advisor is fine when its answer could change the result.

Only after the fixes are merged: if a draft PR exists, rewrite its body (keeping the closing references), comment the code review's reports on it and mark it ready for review. Otherwise, resolve each ticket the way the issue tracker closes work, and report the integration branch.

Hand off in a few lines: which advisors ran ("off by owner request", "none needed", or "solo pass, no independent agents" otherwise), findings adopted and rejected with one line each, and anything left unresolved.
