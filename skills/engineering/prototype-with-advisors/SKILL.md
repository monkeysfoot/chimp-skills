---
name: prototype-with-advisors
description: Build a throwaway prototype to answer a design question, then have read-only designer advisors (Creative, UX) and, for logic, an Adversary critique it in one cooperative pass before you see it.
disable-model-invocation: true
---

# Prototype With Advisors

Build the prototype, then have read-only advisors critique it before the user flips through it. The user gets a better set to choose from, plus each advisor's take, in one handoff.

You are the **lead**. You build, you own every change, and the user picks the winner, not the advisors.

## 1. Build

Call the Skill tool with "prototype" and follow it to build the prototype, up to and not including its "Hand it over" step: stop once the prototype runs. Note which branch it took (UI or logic), the question it answers, and how to run it. Start it if it is a UI prototype, and keep the URL.

## 2. One cooperative advisory pass

Choose advisors from the branch:

| Advisor | Include when | Its question |
| --- | --- | --- |
| **Creative Designer** | UI branch | Are these variants genuinely different answers to the question, and which bolder direction is the set missing? |
| **UX Designer** | Always | Doing the real task in each variant (or the demo), where does a user stall, miss the primary action, or meet a state nobody designed? |
| **Adversary** | Logic branch | Which sequence of actions drives the model into a state it should forbid, or which awkward case has no walkthrough? |

The table is the rule, not a suggestion: include every advisor whose row fires. A small prototype is never on its own a reason to skip one. Honour explicit owner choices over the table: "solo" means none; "use the Creative Designer" on a logic prototype means include it.

Dispatch every chosen advisor at once, concurrently, each as a subagent started with a fresh context window, using the briefs in [ADVISORS.md](./ADVISORS.md). Do not change the prototype until every advisor has reported. If your host cannot run independent subagents, answer each chosen advisor's question yourself and say so in the handoff.

## 3. Resolve

For each finding, adopt, adapt or reject it. Adopted findings change the prototype before the user sees it: a missing direction becomes a new variant (keeping the cap of five, so drop the weakest one to make room), a stall becomes a fix inside its variant, a forbidden state becomes a new walkthrough scenario or a fix to the logic module. Keep the prototype's own rules: throwaway, no polish beyond what the question needs.

No rounds, ballots or vetoes. One targeted factual follow-up to an advisor is fine when its answer could change the result.

## 4. Hand it over

Finish with the "Hand it over" step of `prototype`: the URL and `?variant=` keys, or the HTML file. Then add, in a few lines:

- which advisors ran ("solo by owner request", or "solo pass, no independent agents" when the host could not run them);
- for each advisor that did not run, the row that did not fire;
- findings adopted and rejected, one line each;
- the UX Designer's pick and its one-line reason, labelled as advice. The choice stays the user's.

If `prototype`'s offer to post applies, ask it last, after the advisor notes.

When the user has picked, `prototype`'s capture step still applies: fold the winner into the real code and keep the prototype on a throwaway branch.
