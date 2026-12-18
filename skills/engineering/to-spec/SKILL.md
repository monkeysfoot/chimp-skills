---
name: to-spec
description: Turn the current conversation into a spec, run one cooperative read-only advisor pass over the draft, then publish it to the project issue tracker. Say "no advisors" or pass `--no-advisors` to skip the pass.
disable-model-invocation: true
---

# To Spec

Turn the current conversation into a spec, then have read-only advisors check the draft before it reaches the issue tracker.

You are the **lead**. You hold the conversation, you own the draft, and you decide what happens to every finding. Do NOT interview the user: synthesise what you already know. The spec records decisions the user already made; it is not a place to make new ones. A spec that states something the user never said is a defect.

The issue tracker and triage label vocabulary should have been provided to you. If not, tell the user to run `/setup-chimp-skills`.

## 1. Draft

1. Explore the repo to understand the current state of the codebase, if you haven't already. Use the project's domain glossary vocabulary throughout the spec, and respect any ADRs in the area you're touching.

2. Sketch out the seams at which you're going to test the feature. Existing seams should be preferred to new ones. Use the highest seam possible. If new seams are needed, propose them at the highest point you can. The fewer seams across the codebase, the better: the ideal number is one.

   Check with the user that these seams match their expectations.

3. Write the spec using the template below to a temporary file outside the project (for example under the system temp directory). Do not publish it yet. This draft is the one revision every advisor reads.

## 2. One cooperative advisory pass

Choose advisors from the draft:

| Advisor | Include when | Its question |
| --- | --- | --- |
| **Adversary** | The behaviour has edge cases, state, or rules a counterexample could break | Which input, sequence or state makes two parts of the spec contradict, or leaves an outcome undefined? |
| **Designer** | There is an actual UI journey (screens, an interactive CLI, a form flow) | Walking the journey step by step, where does a user stall, lose work, or meet an undefined state? |

The table is the rule, not a suggestion: include every advisor whose row fires on the draft. A short or seemingly simple draft is never on its own a reason to skip one. Skip an advisor only when its row does not fire: a pure rename or config change with no rules, state or journey takes no Adversary, and a spec with no UI journey takes no Designer. Honour explicit owner choices over the table: "no advisors", "skip advisors", "solo" or `--no-advisors` means none; "use the Designer" means include it.

Dispatch every chosen advisor at once, concurrently, each as a subagent started with a fresh context window, using the briefs in [ADVISORS.md](./ADVISORS.md). They all read the same draft file; do not edit it until every advisor has reported. If your host cannot run independent subagents, answer each chosen advisor's question yourself and say so in the handoff.

## 3. Resolve against the conversation

The advisors saw only the draft and the repo, never the conversation. So sort each finding by what the conversation already says:

| The conversation... | Do this |
| --- | --- |
| Already settles it, and the draft failed to record it | Fix the spec's wording. |
| Contradicts it (the user decided otherwise) | Reject it. The user's decision stands. |
| Is silent, and the fix is wording, a missing case, or an ordinary engineering choice | Adopt or adapt it. |
| Is silent, and the fix would change what the product does or who it affects | Hold it for the user. |

If any findings are held, ask the user about all of them together in **one** message: for each, name the gap, give the concrete alternatives, and say which you recommend. Record the answers in the spec. Anything the user declines to settle goes under **Further Notes** as an open question, never as a decision you made for them.

No rounds, ballots or vetoes. One targeted factual follow-up to an advisor is fine when its answer could change the spec.

## 4. Publish and hand off

Publish the final spec to the project issue tracker. Apply the `ready-for-agent` triage label: no need for additional triage. Delete the temporary draft.

Hand off in a few lines: where the spec was published, which advisors ran ("off by owner request" or "solo pass, no independent agents" where that applies), with the row condition that didn't fire for each advisor that didn't run, findings adopted and rejected with one line each, and any open question left in the spec.

<spec-template>

## Problem Statement

The problem that the user is facing, from the user's perspective.

## Solution

The solution to the problem, from the user's perspective.

## User Stories

A LONG, numbered list of user stories. Each user story should be in the format of:

1. As an <actor>, I want a <feature>, so that <benefit>

<user-story-example>
1. As a mobile bank customer, I want to see balance on my accounts, so that I can make better informed decisions about my spending
</user-story-example>

This list of user stories should be extremely extensive and cover all aspects of the feature.

## Implementation Decisions

A list of implementation decisions that were made. This can include:

- The modules that will be built/modified
- The interfaces of those modules that will be modified
- Technical clarifications from the developer
- Architectural decisions
- Schema changes
- API contracts
- Specific interactions

Do NOT include specific file paths or code snippets. They may end up being outdated very quickly.

Exception: if a prototype produced a snippet that encodes a decision more precisely than prose can (state machine, reducer, schema, type shape), inline it within the relevant decision and note briefly that it came from a prototype. Trim to the decision-rich parts, not a working demo, just the important bits.

## Testing Decisions

A list of testing decisions that were made. Include:

- A description of what makes a good test (only test external behavior, not implementation details)
- Which modules will be tested
- Prior art for the tests (i.e. similar types of tests in the codebase)

## Out of Scope

A description of the things that are out of scope for this spec.

## Further Notes

Any further notes about the feature, including any open question the user declined to settle.

</spec-template>
