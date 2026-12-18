> **Archived.** This skill was removed in v2.0.0 and folded into [prototype](https://aihero.dev/skills-prototype), which now runs the same advisor pass by default (say "no advisors" or pass `--no-advisors` to skip it). The page stays up for reference.

## What it does

`prototype-with-advisors` is [prototype](https://aihero.dev/skills-prototype) with one extra step: after the prototype runs and before you see it, read-only advisors critique it. It builds exactly what `prototype` builds (several radically different UI variants on one route, or a single shareable HTML demo of a state model), then runs one concurrent advisory pass and folds the findings in.

The advisors are read-only [subagents](https://www.aihero.dev/ai-coding-dictionary/subagent), each started with a fresh [context window](https://www.aihero.dev/ai-coding-dictionary/context-window), and they advise without deciding. You still pick the winner. What changes is the set you pick from: variants that were secretly the same idea get pulled apart, the bold direction nobody drafted gets added, and the places a user would stall are fixed before you flip through.

## When to reach for it

You invoke this by typing `/prototype-with-advisors`, and the agent won't reach for it on its own.

| Your situation | Reach for |
| --- | --- |
| You want options for a UI and want them challenged before you choose | `prototype-with-advisors` |
| You want a state model checked for states it should forbid | `prototype-with-advisors` |
| A quick throwaway answer is enough | [prototype](https://aihero.dev/skills-prototype) |
| The design is settled and you're building it | [implement-with-advisors](https://aihero.dev/skills-implement-with-advisors) |

```txt
/prototype-with-advisors three layouts for the settings page
/prototype-with-advisors does the refund state machine handle partial refunds? solo
```

## Two designers, two temperaments

The advisors split by temperament, because a prototype fails in two different ways:

| Advisor | Runs on | Looks for |
| --- | --- | --- |
| **Creative Designer** | UI prototypes | Fluent and bold. Are the variants genuinely different answers, or one idea restyled? Which bolder direction is the set missing? |
| **UX Designer** | Both | Pragmatic. Doing the real task in each variant, where does a user stall, miss the primary action, or hit a state nobody designed? Names a pick, as advice. |
| **Adversary** | Logic demos | Which button sequence drives the model into a state it should forbid? |

The Creative Designer guards against _wallpaper_, the failure `prototype` warns about: three variants that differ only in colour. The UX Designer guards against the opposite, a striking variant nobody can use. Their findings often pull against each other, and the lead resolves them before handing over.

Say `solo` for no advisors, or name one (`use the Creative Designer`) to include it where its row would not fire.

## Common questions

**Do the advisors choose the winning variant?**

No. The UX Designer names a pick with a one-line reason, and the handoff labels it as advice. The choice stays yours, and the interesting answer is still often "the header from B with the sidebar from C".

**Can it post the prototype for other people to open?**

Yes, if you have a skill installed that posts prototypes. As in [prototype](https://aihero.dev/skills-prototype), it asks once, as the last thing in the handoff, after the advisor notes. Nothing is posted unless you say yes.

**Can it add a variant I didn't ask for?**

Yes, when the lead adopts the Creative Designer's missing direction. The cap of five variants still holds, so the weakest existing one is dropped to make room, and the handoff says which.

## It's working if

- The variants disagree about structure, not styling.
- The handoff names which advisors ran, what each changed, and the UX Designer's pick.
- When you flip through, the obvious stalls are already gone and you spend your time on the real choice.

## Where it fits

A drop-in for [prototype](https://aihero.dev/skills-prototype), the detour on the main flow when a question can't be settled in conversation. It's a sibling of the other advisor variants, such as [implement-with-advisors](https://aihero.dev/skills-implement-with-advisors). When you're unsure which fits, [ask-chimp](https://aihero.dev/skills-ask-matt) routes you.
