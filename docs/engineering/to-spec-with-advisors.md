> **Archived.** This skill was removed in v2.0.0 and folded into [to-spec](https://aihero.dev/skills-to-spec), which now runs the same advisor pass by default (say "no advisors" or pass `--no-advisors` to skip it). The page stays up for reference.

## What it does

`to-spec-with-advisors` is [to-spec](https://aihero.dev/skills-to-spec) with one extra step: before the spec reaches your issue tracker, read-only advisors try to break the draft. It synthesises the conversation you just had into a **[spec](https://www.aihero.dev/ai-coding-dictionary/spec)**, checks the test seams with you, writes a draft, runs one concurrent advisory pass, then publishes.

It still does not interview you. The spec records decisions you already made, so an advisor finding never overrides one of them. The advisors are [subagents](https://www.aihero.dev/ai-coding-dictionary/subagent), each started with a fresh [context window](https://www.aihero.dev/ai-coding-dictionary/context-window). They see only the draft and the repo, never the conversation. The lead, who does hold the conversation, sorts what they find.

## When to reach for it

You invoke this by typing `/to-spec-with-advisors`, and the agent won't reach for it on its own.

Reach for it at the same point as `to-spec` (after grilling, when the work spans several sessions) when the feature has edge cases, state, rules or a UI journey worth attacking before anyone builds it. Pick it instead of `to-spec`, not after it.

| Where you are | What to run |
| --- | --- |
| Decided, multi-session, simple and well-understood | [to-spec](https://aihero.dev/skills-to-spec) |
| Decided, multi-session, with rules or a UI journey that could break | `/to-spec-with-advisors` |
| You have a written brief and don't want to be grilled | [spec-with-advisors](https://aihero.dev/skills-spec-with-advisors) |
| You haven't decided anything yet | [grill-with-docs](https://aihero.dev/skills-grill-with-docs) first |

```txt
/to-spec-with-advisors
/to-spec-with-advisors solo
/to-spec-with-advisors use the Designer
```

## Prerequisites

The spec is published as an issue, so [setup-chimp-skills](https://aihero.dev/skills-setup-matt-pocock-skills) must first configure a tracker and the triage-label vocabulary for this repo.

## Sorting findings against the conversation

An advisor that can't see the conversation will sometimes "find" a gap you already closed, or push against something you deliberately chose. So the lead sorts every finding by what the conversation says:

| The conversation... | What happens |
| --- | --- |
| Already settles it, but the draft missed it | The spec's wording is fixed |
| Decided otherwise | The finding is rejected |
| Is silent, and the fix is wording or an ordinary engineering choice | The finding is adopted |
| Is silent, and the fix changes what the product does | It's held for you |

Held findings come to you together in one message, each with alternatives and a recommendation. Anything you decline to settle is recorded as an open question, never as a decision made on your behalf.

## Common questions

**Why not run `to-spec` and then `spec-with-advisors` on the result?**
`spec-with-advisors` starts from a brief and makes its own decisions where it can; pointed at a finished spec, it would re-decide things you already settled. This skill keeps the conversation as the authority and adds only the check.

**Does it always run both advisors?**
No. The Adversary joins when behaviour has rules or state a counterexample could break, and the Designer only for an actual UI journey. Each joins whenever its trigger fires, however short the spec; only a change with no rules, state or journey (a rename, a config tweak) gets none, and the handoff says which trigger didn't fire.

## It's working if

- You're asked at most one extra question, and only about gaps the conversation never touched.
- No finding in the published spec contradicts something you said.
- The handoff names the advisors that ran and says which findings were rejected, with a reason for each.

## Where it fits

```txt
grill-with-docs → to-spec-with-advisors → to-tickets → implement → code-review → retro
```

It replaces [to-spec](https://aihero.dev/skills-to-spec) on the multi-session branch of the main chain. Upstream, [grill-with-docs](https://aihero.dev/skills-grill-with-docs) makes the decisions it records; downstream, [to-tickets](https://aihero.dev/skills-to-tickets) slices the spec. When you're unsure which skill fits, [ask-chimp](https://aihero.dev/skills-ask-matt) routes you.
