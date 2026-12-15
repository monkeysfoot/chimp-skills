# Chimp Skills: Skills For Real Engineers

> [!NOTE]
> **This is a fork.** Chimp Skills is a fork of [mattpocock/skills](https://github.com/mattpocock/skills) by Matt Pocock, taken at upstream revision [`1f8d61c`](https://github.com/mattpocock/skills/commit/1f8d61cb8488f474a657391d7d7bdb78a36642d7) (2026-12-03, plugin version 1.3.2), and last synced with upstream at [`665a2d0`](https://github.com/mattpocock/skills/commit/665a2d04a818b88e57e5f535f958794134857c25) (2026-12-14). Every skill, idea and word of prose here started there; the credit is his. Released under the same [MIT license](./LICENSE), with the original copyright notice kept.

## Lineage and what changed

```txt
mattpocock/skills @ 1f8d61c  (Matt Pocock, MIT)
        │
        └── chimp-skills  (this fork)
              ├── renamed: "Matt" / "Matt Pocock" → "Chimp" throughout the skills
              └── added:   spec-with-advisors, to-spec-with-advisors, triage-with-advisors, implement-with-advisors, implement-spec-with-advisors,
                           prototype-with-advisors, repo-status, tickets
```

**The rename.** Every skill from the upstream plugin now uses the name *chimp* where it used *matt* or *Matt Pocock*:

| Upstream | This fork |
| --- | --- |
| plugin `mattpocock-skills` | plugin `chimp-skills` |
| marketplace `mattpocock` | marketplace `chimp` |
| `/ask-matt` | `/ask-chimp` |
| `/setup-matt-pocock-skills` | `/setup-chimp-skills` |
| "Matt", "Matt Pocock" in skill and doc prose | "Chimp" |

The rename is cosmetic. It deliberately leaves alone: [`LICENSE`](./LICENSE) (copyright stays with Matt Pocock), [`CHANGELOG.md`](./CHANGELOG.md) (upstream history), the per-skill `CREDITS.md` files, and every URL into upstream (`github.com/mattpocock/...`, `skills.sh/mattpocock/...`, `aihero.dev/...` docs pages), since rewriting a link would break it. Links in `docs/` to `aihero.dev` therefore point at upstream's published pages, under upstream names. `setup-chimp-skills` still refuses to file issues into `mattpocock/skills`.

**The additions.** [`/spec-with-advisors`](./skills/engineering/spec-with-advisors/SKILL.md) turns a build, feature or port brief into one build-ready `SPEC.md`, using one cooperative pass of read-only advisors, then stops. It adapts upstream's `grilling`, `to-spec`, `tdd` and `domain-modeling`; see its [CREDITS.md](./skills/engineering/spec-with-advisors/CREDITS.md).

```txt
/spec-with-advisors Add CSV export to the reports page. Admins only. solo
```

[`/triage-with-advisors`](./skills/engineering/triage-with-advisors/SKILL.md) is its companion for the issue tracker: it triages a batch of incoming issues, has read-only advisors check the drafted outcomes, and asks you to approve the batch once before it applies labels, comments and closes. It adapts upstream's `triage`; see its [CREDITS.md](./skills/engineering/triage-with-advisors/CREDITS.md).

```txt
/triage-with-advisors everything that needs attention
```

[`/prototype-with-advisors`](./skills/engineering/prototype-with-advisors/SKILL.md) runs upstream's `prototype`, then has two read-only designers critique it before you see it: a **Creative Designer** who checks the variants are genuinely different and adds the direction the set is missing, and a pragmatic **UX Designer** who does the real task in each one. Logic prototypes get the UX Designer and an Adversary instead. See its [CREDITS.md](./skills/engineering/prototype-with-advisors/CREDITS.md).

```txt
/prototype-with-advisors three layouts for the settings page
```

To pull upstream changes: `git remote add upstream https://github.com/mattpocock/skills.git && git fetch upstream && git merge upstream/main`, then re-run the rename on whatever arrives.

The rest of this README is upstream's, lightly adjusted. "I" and "my" below are Matt Pocock speaking about the original skills.

---

My agent skills that I use every day to do real engineering - not vibe coding.

Developing real applications is hard. Approaches like GSD, BMAD, and Spec-Kit try to help by owning the process. But while doing so, they take away your control and make bugs in the process hard to resolve.

These skills are designed to be small, easy to adapt, and composable. They work with any model. They're based on decades of engineering experience. Hack around with them. Make them your own. Enjoy.

Upstream's newsletter covers the original skills: [Sign Up To The Newsletter](https://www.aihero.dev/s/skills-newsletter)

## Installation

This fork is not in `claude-plugins-official`, so install it from its own marketplace. The fork lives at [monkeysfoot/chimp-skills](https://github.com/monkeysfoot/chimp-skills); a local path to a checkout also works. If the upstream `mattpocock-skills` plugin is installed, uninstall it first, or you get every skill twice.

### 1. Get the skills

<details>
<summary><strong>Claude Code</strong></summary>

```bash
# Only if the upstream plugin is installed, or you get every skill twice:
claude plugin uninstall mattpocock-skills@claude-plugins-official

claude plugin marketplace add monkeysfoot/chimp-skills
claude plugin install chimp-skills@chimp
```

Restart Claude Code, or run `/reload-plugins` in a running session. The skills appear namespaced: `/chimp-skills:spec-with-advisors`, `/chimp-skills:triage-with-advisors`, `/chimp-skills:ask-chimp`, and so on.

To pick up later changes:

```bash
claude plugin marketplace update chimp
claude plugin update chimp-skills@chimp
```

A marketplace you add yourself may not update on its own. To have it update automatically, turn on auto-update for the `chimp` marketplace under **`/plugin` → Marketplaces**.

**Hacking on the skills locally.** Install from a clone instead, so your edits take effect without a push:

```bash
git clone https://github.com/monkeysfoot/chimp-skills.git
claude plugin marketplace add ./chimp-skills
claude plugin install chimp-skills@chimp
```

</details>

<details>
<summary><strong>Codex</strong></summary>

```bash
codex plugin marketplace add monkeysfoot/chimp-skills
codex plugin add chimp-skills@chimp
```

</details>

<details>
<summary><strong>GitHub Copilot</strong> (CLI and VS Code)</summary>

```bash
copilot plugin marketplace add monkeysfoot/chimp-skills
copilot plugin install chimp-skills@chimp
```

In VS Code, run **Chat: Install Plugin From Source** and enter `https://github.com/monkeysfoot/chimp-skills`.

</details>

<details>
<summary><strong>Gemini CLI</strong> (manual updates)</summary>

```bash
gemini skills install https://github.com/monkeysfoot/chimp-skills.git --path skills/engineering
gemini skills install https://github.com/monkeysfoot/chimp-skills.git --path skills/productivity
```

</details>

<details>
<summary><strong>Any other agent, or editable files</strong> (manual updates)</summary>

```bash
pnpm dlx skills@latest add monkeysfoot/chimp-skills -a <agent>  # cursor, opencode, devin, windsurf, amp, pi; omit -a to choose
```

When the installer asks which skills to take, include `setup-chimp-skills`.

To install one skill exactly as it was at a commit, pin the installer and use the full SHA:

```bash
pnpm dlx skills@1.10.1 add https://github.com/monkeysfoot/chimp-skills/tree/<full-sha>/skills/engineering/domain-modeling --copy
```

`skills-lock.json` records the commit it came from.

</details>

<details>
<summary><strong>Local symlinks</strong> (this checkout)</summary>

```bash
scripts/link-skills.sh
```

</details>

### 2. Run `/setup-chimp-skills`

In your agent, run it once per repo. It will:

- Ask you which issue tracker you want to use (GitHub, GitLab, local files, or anything else you describe)
- Ask you what labels you apply to tickets when you triage them (`/triage` uses labels)
- Ask you where you want to save any docs we create

### 3. Bam - you're ready to go.

## Why These Skills Exist

I built these skills as a way to fix common failure modes I see with Claude Code, Codex, and other coding agents.

### #1: The Agent Didn't Do What I Want

> "No-one knows exactly what they want"
>
> David Thomas & Andrew Hunt, [The Pragmatic Programmer](https://www.amazon.co.uk/Pragmatic-Programmer-Anniversary-Journey-Mastery/dp/B0833F1T3V)

**The Problem**. The most common failure mode in software development is misalignment. You think the dev knows what you want. Then you see what they've built - and you realize it didn't understand you at all.

This is just the same in the AI age. There is a communication gap between you and the agent. The fix for this is a **grilling session** - getting the agent to ask you detailed questions about what you're building.

**The Fix** is to use:

- [`/grill-me`](./skills/productivity/grill-me/SKILL.md) - for non-code uses
- [`/grill-with-docs`](./skills/engineering/grill-with-docs/SKILL.md) - same as [`/grill-me`](./skills/productivity/grill-me/SKILL.md), but adds more goodies (see below)

These are my most popular skills. They help you align with the agent before you get started, and think deeply about the change you're making. Use them _every_ time you want to make a change.

### #2: The Agent Is Way Too Verbose

> With a ubiquitous language, conversations among developers and expressions of the code are all derived from the same domain model.
>
> Eric Evans, [Domain-Driven-Design](https://www.amazon.co.uk/Domain-Driven-Design-Tackling-Complexity-Software/dp/0321125215)

**The Problem**: At the start of a project, devs and the people they're building the software for (the domain experts) are usually speaking different languages.

I felt the same tension with my agents. Agents are usually dropped into a project and asked to figure out the jargon as they go. So they use 20 words where 1 will do.

**The Fix** for this is a shared language. It's a document that helps agents decode the jargon used in the project.

<details>
<summary>
Example
</summary>

Here's an example [glossary](https://github.com/mattpocock/course-video-manager/blob/076a5a7a182db0fe1e62971dd7a68bcadf010f1c/CONTEXT.md) (still named `CONTEXT.md` at that pinned commit, from before the skills renamed the convention), from my `course-video-manager` repo. Which one is easier to read?

- **BEFORE**: "There's a problem when a lesson inside a section of a course is made 'real' (i.e. given a spot in the file system)"
- **AFTER**: "There's a problem with the materialization cascade"

This concision pays off session after session.

</details>

This is built into [`/grill-with-docs`](./skills/engineering/grill-with-docs/SKILL.md). It's a grilling session, but that helps you build a shared language with the AI, and document hard-to-explain decisions in ADR's.

It's hard to explain how powerful this is. It might be the single coolest technique in this repo. Try it, and see.

> [!TIP]
> A shared language has many other benefits than reducing verbosity:
>
> - **Variables, functions and files are named consistently**, using the shared language
> - As a result, the **codebase is easier to navigate** for the agent
> - The agent also **spends fewer tokens on thinking**, because it has access to a more concise language

### #3: The Code Doesn't Work

> "Always take small, deliberate steps. The rate of feedback is your speed limit. Never take on a task that’s too big."
>
> David Thomas & Andrew Hunt, [The Pragmatic Programmer](https://www.amazon.co.uk/Pragmatic-Programmer-Anniversary-Journey-Mastery/dp/B0833F1T3V)

**The Problem**: Let's say that you and the agent are aligned on what to build. What happens when the agent _still_ produces crap?

It's time to look at your feedback loops. Without feedback on how the code it produces actually runs, the agent will be flying blind.

**The Fix**: You need the usual tranche of feedback loops: static types, browser access, and automated tests.

For automated tests, a red-green-refactor loop is critical. This is where the agent writes a failing test first, then fixes the test. This helps give the agent a consistent level of feedback that results in far better code.

I've built a **[`/tdd`](./skills/engineering/tdd/SKILL.md) skill** you can slot into any project. It encourages red-green-refactor and gives the agent plenty of guidance on what makes good and bad tests.

For debugging, I've also built a **[`/diagnosing-bugs`](./skills/engineering/diagnosing-bugs/SKILL.md)** skill that wraps best debugging practices into a disciplined loop, gated phase by phase.

### #4: We Built A Ball Of Mud

> "Invest in the design of the system _every day_."
>
> Kent Beck, [Extreme Programming Explained](https://www.amazon.co.uk/Extreme-Programming-Explained-Embrace-Change/dp/0321278658)

> "The best modules are deep. They allow a lot of functionality to be accessed through a simple interface."
>
> John Ousterhout, [A Philosophy Of Software Design](https://www.amazon.co.uk/Philosophy-Software-Design-2nd/dp/173210221X)

**The Problem**: Most apps built with agents are complex and hard to change. Because agents can radically speed up coding, they also accelerate software entropy. Codebases get more complex at an unprecedented rate.

**The Fix** for this is a radical new approach to AI-powered development: caring about the design of the code.

This is built in to every layer of these skills:

- [`/to-spec`](./skills/engineering/to-spec/SKILL.md) quizzes you about which modules you're touching before creating a spec

And crucially, [`/improve-codebase-architecture`](./skills/engineering/improve-codebase-architecture/SKILL.md) surveys a codebase for deepening opportunities and hands you the candidates. I recommend running it on your codebase once every few days. It is a survey, not a rescue: on a genuinely old codebase it will find real candidates, but it won't untangle the mud for you.

### Summary

Software engineering fundamentals matter more than ever. These skills are my best effort at condensing these fundamentals into repeatable practices, to help you ship the best apps of your career. Enjoy.

## Reference

These split on one axis: who can invoke them. **User-invoked** skills are reachable only when you type them (e.g. `/grill-me`); their job is to orchestrate. **Model-invoked** skills can be invoked by you _or_ reached for automatically by the agent when the task fits; they hold the reusable discipline. A user-invoked skill may invoke model-invoked skills, but never another user-invoked one.

### Engineering

Skills I use daily for code work.

**User-invoked**

- **[ask-chimp](./skills/engineering/ask-chimp/SKILL.md)**: Ask which skill or flow fits your situation. A router over the user-invoked skills in this repo.
- **[grill-with-docs](./skills/engineering/grill-with-docs/SKILL.md)**: Grilling session that also builds your project's domain model, sharpening terminology and updating `GLOSSARY.md` and ADRs inline.
- **[triage](./skills/engineering/triage/SKILL.md)**: Move issues through a state machine of triage roles.
- **[triage-with-advisors](./skills/engineering/triage-with-advisors/SKILL.md)**: Triage a batch of incoming issues in one go. A lead decides each outcome, one concurrent pass of read-only advisors checks the drafts, and you approve the batch once before anything reaches the tracker. New in this fork.
- **[improve-codebase-architecture](./skills/engineering/improve-codebase-architecture/SKILL.md)**: Scan a codebase for deepening opportunities, present them as a visual HTML report, then grill through whichever one you pick.
- **[setup-chimp-skills](./skills/engineering/setup-chimp-skills/SKILL.md)**: Configure this repo for the engineering skills (issue tracker, triage labels, domain doc layout). Run once per repo before using the other engineering skills.
- **[to-spec](./skills/engineering/to-spec/SKILL.md)**: Turn the current conversation into a spec and publish it to the issue tracker. No interview, just synthesizes what you've already discussed.
- **[to-spec-with-advisors](./skills/engineering/to-spec-with-advisors/SKILL.md)**: `to-spec` plus one concurrent pass of read-only advisors (Adversary, Designer) on the draft before it is published. Findings are sorted against the conversation, and only gaps it never touched come back to you, in one message. New in this fork.
- **[spec-with-advisors](./skills/engineering/spec-with-advisors/SKILL.md)**: Turn a build, feature or port brief into one build-ready `SPEC.md`. A lead self-grills the brief, asks you only about material choices, runs one concurrent pass of read-only advisors, then stops. New in this fork.
- **[to-tickets](./skills/engineering/to-tickets/SKILL.md)**: Break any plan, spec, or conversation into a set of tracer-bullet tickets, each declaring its blocking edges, written as text in a local file, or as native blocking links on a real tracker.
- **[implement](./skills/engineering/implement/SKILL.md)**: Build the work described by a spec or set of tickets, driving `/tdd` at pre-agreed seams and closing out with `/code-review` before committing.
- **[implement-spec](./skills/engineering/implement-spec/SKILL.md)**: Implement a whole spec on one integration branch. Works the tickets as a task graph, running implementer subagents across the ready frontier for maximum concurrency, then closes out with `/code-review`.
- **[implement-with-advisors](./skills/engineering/implement-with-advisors/SKILL.md)**: `implement` plus one concurrent pass of read-only advisors (Adversary, Test Skeptic, Designer) on the committed diff, resolved with the `code-review` findings in one fix commit. New in this fork.
- **[implement-spec-with-advisors](./skills/engineering/implement-spec-with-advisors/SKILL.md)**: `implement-spec` plus one concurrent pass of read-only advisors (Adversary, Coverage Advisor, Designer) on the finished integration branch, resolved with the `code-review` findings before the PR is marked ready. New in this fork.
- **[prototype-with-advisors](./skills/engineering/prototype-with-advisors/SKILL.md)**: `prototype` plus one concurrent pass of read-only advisors before you see it: a Creative Designer and a UX Designer for UI variants, the UX Designer and an Adversary for a logic demo. New in this fork.
- **[wayfinder](./skills/engineering/wayfinder/SKILL.md)**: Plan a huge chunk of work, more than one agent session can hold, as a shared map of decision tickets on the issue tracker, and resolve them one at a time until the way to the destination is clear.
- **[retro](./skills/engineering/retro/SKILL.md)**: Suggest improvements to the coding agent's environment (navigation, automated checks, coding standards, steering files, tooling) after a session, most severe first.

**Model-invoked**

- **[prototype](./skills/engineering/prototype/SKILL.md)**: Build a throwaway prototype to answer a design question, either a single shareable HTML file for state/logic questions, or several radically different UI variations toggleable from one route.
- **[diagnosing-bugs](./skills/engineering/diagnosing-bugs/SKILL.md)**: Disciplined diagnosis loop for hard bugs and performance regressions: build a feedback loop that goes red on this bug → minimise → hypothesise → instrument → fix → regression-test.
- **[research](./skills/engineering/research/SKILL.md)**: Investigate a question against high-trust primary sources and capture the findings as a cited Markdown file in the repo, run as a background agent.
- **[tdd](./skills/engineering/tdd/SKILL.md)**: Test-driven development with a red-green-refactor loop. Builds features or fixes bugs one vertical slice at a time.
- **[domain-modeling](./skills/engineering/domain-modeling/SKILL.md)**: Actively build and sharpen a project's domain model: challenge terms against the glossary, stress-test with edge-case scenarios, and update `GLOSSARY.md` and ADRs inline.
- **[codebase-design](./skills/engineering/codebase-design/SKILL.md)**: Shared discipline and vocabulary for designing deep modules: a lot of behaviour behind a small interface, placed at a clean seam, testable through that interface.
- **[code-review](./skills/engineering/code-review/SKILL.md)**: Two-axis review of the diff since a fixed point: **Standards** (does it follow the repo's coding standards, plus a Fowler smell baseline?) and **Spec** (does it faithfully implement the originating issue/spec?), run as parallel sub-agents so neither pollutes the other.
- **[pr](./skills/engineering/pr/SKILL.md)**: The shape a pull request body should take: a summary as the smallest visual that makes the change clear, before/after evidence that it works, and a merge-danger call (one-way or two-way door, plus blast radius).
- **[repo-status](./skills/engineering/repo-status/SKILL.md)**: Quick read-only summary of a git repo's state in ten lines or fewer: branch, sync with its remote, uncommitted and untracked files, stashes, and leftover branches.
- **[tickets](./skills/engineering/tickets/SKILL.md)**: List the tracker's issues as a table (number, title, a tick when closed, status, and a two-line description each), open by default and filtered by whatever you type after it.
- **[wizard](./skills/engineering/wizard/SKILL.md)**: Generate an interactive bash wizard that walks a human through steps only they can perform: provisioning infrastructure, setting up credentials or CI secrets, walking an unfamiliar third-party dashboard, or running a one-off migration or cutover.

### Productivity

General workflow tools, not code-specific.

**User-invoked**

- **[grill-me](./skills/productivity/grill-me/SKILL.md)**: Get relentlessly interviewed about a plan or design until every branch of the design tree is resolved.
- **[handoff](./skills/productivity/handoff/SKILL.md)**: Compact the current conversation into a handoff document so another agent can continue the work.
- **[teach](./skills/productivity/teach/SKILL.md)**: Teach the user a new skill or concept over multiple sessions, using the current directory as a stateful teaching workspace.
- **[to-questionnaire](./skills/productivity/to-questionnaire/SKILL.md)**: Turn a decision you can't answer alone into a Markdown questionnaire for the one person who can, filled in async, or together over a meeting. It grills you about the send (who it's for, what you need back), not the subject.
- **[wait-what](./skills/productivity/wait-what/SKILL.md)**: Fire this the moment a message doesn't land. The agent re-pitches it with the context you're missing, in plain English, using your `GLOSSARY.md` vocabulary.

**Model-invoked**

- **[grilling](./skills/productivity/grilling/SKILL.md)**: Interview the user relentlessly about a plan, decision, or idea until every branch of the design tree is resolved. The reusable interview primitive behind `grill-me`, `grill-with-docs`, `triage`, `wayfinder` and `improve-codebase-architecture`.
- **[writing-for-agents](./skills/productivity/writing-for-agents/SKILL.md)**: Writing documents for agents: skills, AGENTS.md/CLAUDE.md, and any doc an agent reaches by a pointer.
