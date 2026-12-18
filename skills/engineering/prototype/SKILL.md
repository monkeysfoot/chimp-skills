---
name: prototype
description: Build a throwaway prototype to answer a design question. Use when the user wants to sanity-check whether a state model or logic feels right, or explore what a UI should look like. Read-only designer advisors critique it before hand-over unless the user says "no advisors" or passes `--no-advisors`.
---

# Prototype

A prototype is **throwaway code that answers a question**. The question decides the shape.

You are the **lead**. You build it, read-only advisors critique it in one pass before the user sees it, and you own every change. The user picks the winner, not the advisors.

## Pick a branch

Identify which question is being answered, using the user's prompt, the surrounding code, or by asking if the user is around:

- **"Does this logic / state model feel right?"** → read [LOGIC.md](LOGIC.md).
- **"What should this look like?"** → read [UI.md](UI.md).

The two branches produce very different artifacts, so getting this wrong wastes the whole prototype. If the question is genuinely ambiguous and the user isn't reachable, default to whichever branch better matches the surrounding code (a backend module → logic; a page or component → UI) and state the assumption at the top of the prototype.

## Rules that apply to both

1. **Throwaway from day one, and clearly marked as such.** Locate the prototype code close to where it will actually be used (next to the module or page it's prototyping for) so context is obvious, but name it so a casual reader can see it's a prototype, not production. For throwaway UI routes, obey whatever routing convention the project already uses; don't invent a new top-level structure.
2. **Trivial to run.** A UI prototype starts from one command in the project's task runner: `pnpm <name>`, `python <path>`, `bun <path>`, etc. A logic demo is a single HTML file the user double-clicks. Either way, no thinking required to start it.
3. **No persistence by default.** State lives in memory. Persistence is the thing the prototype is _checking_, not something it should depend on. If the question explicitly involves a database, hit a scratch DB or a local file with a clear "PROTOTYPE, wipe me" name.
4. **Skip the polish.** No tests, no error handling beyond what makes the prototype _runnable_, no abstractions. The point is to learn something fast.
5. **Surface the state.** After every action (logic) or on every variant switch (UI), print or render the full relevant state so the user can see what changed.
6. **Capture it when done.** Fold any validated decision into the real code, then capture the prototype itself as a **primary source**: commit it to a throwaway branch, out of main, and leave a context pointer to that branch on the implementation issue. Capture the answer too (the verdict and the question it settled) in the issue or a commit. The main branch keeps only the validated decision.
7. **Advisor pass before hand-over.** Once the prototype runs, and before the branch's "Hand it over" step, run the advisor pass below.
8. **Offer to post it, once.** At the branch's "Hand it over" step, look through your available skills for one that posts prototypes for other people to open. If there is one, end the hand-over with a single question, asked last, after the advisor notes: would they like it posted? On a yes, call the Skill tool with that skill and let it settle everything else. If there is none, hand over without mentioning posting.

## Advisor pass

Run it once, after the prototype runs and before the user flips through it. Start a UI prototype and keep its URL. Choose advisors from the branch:

| Advisor | Include when | Its question |
| --- | --- | --- |
| **Creative Designer** | UI branch | Are these variants genuinely different answers to the question, and which bolder direction is the set missing? |
| **UX Designer** | Always | Doing the real task in each variant (or the demo), where does a user stall, miss the primary action, or meet a state nobody designed? |
| **Adversary** | Logic branch | Which sequence of actions drives the model into a state it should forbid, or which awkward case has no walkthrough? |

The table is the rule, not a suggestion: include every advisor whose row fires. A small prototype is never on its own a reason to skip one. Honour explicit owner choices over the table: "no advisors", "skip advisors", "solo" or `--no-advisors` means none; "use the Creative Designer" on a logic prototype means include it.

Dispatch every chosen advisor at once, concurrently, each as a subagent started with a fresh context window, using the briefs in [ADVISORS.md](./ADVISORS.md). Do not change the prototype until every advisor has reported. If your host cannot run independent subagents, answer each chosen advisor's question yourself and say so in the hand-over.

For each finding, adopt, adapt or reject it. Adopted findings change the prototype before the user sees it: a missing direction becomes a new variant (keeping the cap of five, so drop the weakest one to make room), a stall becomes a fix inside its variant, a forbidden state becomes a new walkthrough scenario or a fix to the logic module. Keep the prototype's own rules: throwaway, no polish beyond what the question needs. No rounds, ballots or vetoes. One targeted factual follow-up to an advisor is fine when its answer could change the result.

At the branch's "Hand it over" step, add in a few lines:

- which advisors ran ("off by owner request", or "solo pass, no independent agents" when the host could not run them);
- for each advisor that did not run, the row that did not fire;
- findings adopted and rejected, one line each;
- the UX Designer's pick and its one-line reason, labelled as advice. The choice stays the user's.
