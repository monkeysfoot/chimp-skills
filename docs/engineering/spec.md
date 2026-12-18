## What it does

`spec` takes a brief for a new build, a feature, or a port and leaves one build-ready `SPEC.md`, then stops. A single **lead** owns the draft and answers its own questions from your instructions, the repo, and any reference, so you are interrupted only when a choice would materially change the product or its compatibility and nothing on hand can settle it.

Once the draft is coherent, the lead runs one **cooperative advisory pass**: read-only [subagents](https://www.aihero.dev/ai-coding-dictionary/subagent) acting as advisors (Adversary, Designer, Port Advisor) look at the same draft at the same time, each with its own question, and each returns at most three concrete findings. The lead decides what to adopt. There is no voting, no debate round, and no second pass.

## When to reach for it

You invoke this by typing `/spec`, and the agent won't reach for it on its own.

Reach for it when you have a brief and want a spec an independent implementer can pick up in a fresh session, without sitting through a grilling. For a spec built from a conversation you already had, use [to-spec](https://aihero.dev/skills-to-spec), which runs the same advisor check on it. For an interview where you make every decision yourself, use [grill-with-docs](https://aihero.dev/skills-grill-with-docs).

```txt
/spec Port the `slugify` CLI from upstream v2.1.0 to a Rust binary in tools/slugify. Keep output byte-identical, except emit errors as JSON.
```

The advisor pass runs by default. Add "no advisors", "skip advisors", "solo" or `--no-advisors` to skip it, or name one ("use the Designer") to include it.

## Owner requirement, decision, assumption

Everything the lead settles lands in one of three kinds, and the spec labels them apart. An **owner requirement** is something you said. A **decision** is an ordinary engineering choice delegated to the lead. An **assumption** is a consequential call the evidence did not settle; it is labelled so you can overturn it in one line.

When only you can answer, the lead asks one focused question with the concrete alternatives and their effect. In a run where nobody can answer, it writes the spec on its recommendation and lists the question under **Open owner decisions**.

## What it leaves behind

One file: `SPEC.md` at the project's spec location, or the project root. If an unrelated `SPEC.md` already lives there, the new spec goes to `specs/<feature-slug>/SPEC.md`. It touches no source, scaffolding, `.gitignore`, dependencies, glossary, ADRs, or tracker, and it does not commit.

## Common questions

**Where did `spec-with-advisors` go?**
It was renamed to `spec`. The behaviour is the same, and the advisor pass is still on unless you say "no advisors" or pass `--no-advisors`.

**What if my brief is thin?**
It still writes the whole spec, but it won't call it ready. When the problem, the primary user or the scope rests mostly on the lead's own assumptions, the spec is marked `draft, thin brief`, and the handoff opens with the three assumptions most worth checking, each with its alternative. For an idea that isn't a brief yet, it points you to [grill-with-docs](https://aihero.dev/skills-grill-with-docs).

**Does it always run all three advisors?**
No. The Adversary joins when behaviour has rules or state a counterexample could break, the Designer only for an actual UI journey, the Port Advisor only on ports. Each joins whenever its trigger fires, however short the brief; only a change with no rules, state or journey (a rename, a config tweak) gets none, and the handoff says which trigger didn't fire.

**What if my agent can't run subagents?**
The lead answers each advisor's question itself and says in the handoff that the pass was solo.

**Why won't it ask me about the reference version on a new build?**
Port questions belong to the port path only. On a port it asks once, in one message, for whatever is missing among the pinned reference, the target, and the intended differences.

## It's working if

- You are asked at most one or two questions, each with alternatives and a recommendation.
- Every acceptance example uses concrete values.
- The Advisor input section names only advisors that actually ran, and only advice that changed the spec.
- `git status` afterwards shows the spec and nothing else.

## Where it fits

```txt
spec → to-tickets or implement → code-review → retro
```

It replaces the grill-then-[to-spec](https://aihero.dev/skills-to-spec) pair when you'd rather hand over a brief than be interviewed. Downstream, [to-tickets](https://aihero.dev/skills-to-tickets) can slice the spec, or [implement](https://aihero.dev/skills-implement) can build it directly. When you're unsure which skill fits, [ask-chimp](https://aihero.dev/skills-ask-chimp) routes you.
