# implement-with-advisors and implement-spec-with-advisors: Spec

Kind: feature. Status: ready to build.

## Problem and outcome
The owner has `implement` (one piece of work, built and reviewed in one session) and `implement-spec` (a spec plus tickets built as a task graph by subagents). Both end in a single `code-review`, which checks standards and spec conformance but nobody tries to break the result. `spec-with-advisors` and `triage-with-advisors` already add one cooperative, read-only advisory pass to their base skills. Once this ships, two new user-invoked skills exist as the same kind of companions: `implement-with-advisors` (of `implement`) and `implement-spec-with-advisors` (of `implement-spec`). Each keeps its base skill's flow and adds one concurrent advisory pass on the finished work, resolved by the lead before the work is handed back.

## Scope
In:
- Two new skills in the `engineering` bucket, each with `SKILL.md`, `ADVISORS.md` and `agents/openai.yaml`.
- All repo bookkeeping `CLAUDE.md` requires for promoted skills (see Constraints).

Out:
- Changing `implement`, `implement-spec`, `code-review`, or the existing `*-with-advisors` skills.
- Per-ticket advisory passes, voting, vetoes or multiple rounds.
- Advisors that edit code, commit, or touch the tracker.
- Replacing `code-review`: it stays in both new skills.

## Behaviour
Shared by both skills:

R1. Both are user-invoked only (`disable-model-invocation: true`, `allow_implicit_invocation: false`). Neither calls the Skill tool for `implement` or `implement-spec` (user-invoked skills cannot be reached); each restates its base flow.
R2. The base flow is reproduced faithfully. `implement-with-advisors`: ticket lookup (state its title; ask if ambiguous), `tdd` at pre-agreed seams, typecheck and single-file tests regularly, full suite once, commit. `implement-spec-with-advisors`: tracker config from `/setup-chimp-skills`, integration branch, optional exploration subagent, fresh implementer per ticket in its own worktree, merger subagent, frontier-driven concurrency, final integration-branch review, draft PR or ticket closing, worktree cleanup.
R3. There is exactly one advisory pass, run after the work is committed and before the final handoff. Advisors run concurrently, each as a subagent with a fresh context window (say so explicitly), briefed from the skill's `ADVISORS.md`, and are read-only: no edits to the repo, no git state changes, no tracker writes. Anything they must run goes in a disposable copy or worktree outside the project, removed afterward.
R4. Each advisor reports at most three findings, each concrete (a failing input and command output, a requirement with no covering test, a code path), in a fixed shape: Affects, Evidence, Proposed fix. "No findings" is valid.
R5. The lead owns the result: for each finding adopt, adapt or reject. Fixes are committed on top (`implement-with-advisors`: by the lead; `implement-spec-with-advisors`: by one fresh implementer subagent, together with `code-review` fixes). No rounds, ballots or vetoes; one targeted factual follow-up to an advisor is allowed.
R6. Owner honours: "solo" skips advisors; "use the Adversary" forces it. If the host cannot run independent subagents, the lead answers each advisor's question itself and says so in the handoff.
R7. The handoff names which advisors ran (or "solo" / "none needed"), findings adopted and rejected with one line each, and anything left unresolved.

`implement-with-advisors` specifics:

R8. Advisors, chosen from the committed diff: **Adversary** (include when the work has edge cases, state or rules: find an input or sequence that breaks acceptance criteria while tests still pass, reproducing it in a disposable copy) and **Test Skeptic** (include when tests were written: would the tests still pass if the behaviour were wrong, e.g. asserting internals, mocking the seam under test, missing the failure cases) and **Designer** (include when the diff changes UI a user walks through: run the app in a disposable copy and walk the journey as a first-time and a returning user, finding stalls, lost work, undefined empty or error states and missing feedback; judge the journey, not visual style). A trivial change takes none.
R9. `code-review` runs concurrently with, or immediately after, the advisors; its findings and the advisors' are resolved together in one fix commit.

`implement-spec-with-advisors` specifics:

R10. The advisory pass runs once, on the integration branch after every ticket is merged, concurrently with `code-review`. Advisors: **Adversary** (cross-ticket integration: behaviour that spans tickets so no single ticket's tests cover it, and spec acceptance examples that fail end to end) **Coverage Advisor** (map each spec requirement and acceptance example to merged code and a test; flag tickets closed while their requirement is unmet or untested) and **Designer** (walk the spec's UI journey end to end on the integration branch for the same stalls, lost work and undefined states). Include each only when the spec has the matching surface; a one-ticket spec takes none.
R11. Advisors and the lead point to the spec, tickets and commits by context pointer rather than pasting them. The PR is marked ready, or tickets closed, only after the fixes are merged.

## Acceptance examples
- R1: given the finished skills, when each `SKILL.md` and `agents/openai.yaml` is read, then both carry the user-invoked markers and neither names `implement` or `implement-spec` as a Skill tool call.
- R3: given a skill file, when its advisory step is read, then it says advisors start with a fresh context window, run concurrently, and are read-only, and `ADVISORS.md` repeats the read-only rule and the disposable-copy rule.
- R8: given a one-line typo fix with no new tests, when `implement-with-advisors` reaches its advisory step, then it runs no advisors and the handoff says "none needed".
- R8: given a diff that adds a form flow, when the advisory step is read, then a Designer is dispatched to walk the journey in a disposable copy.
- R8: given a feature whose tests mock the module under test, when the Test Skeptic is briefed, then its question targets whether those tests would pass against a broken implementation.
- R10: given a spec with three tickets where ticket A's output feeds ticket C, when the integration branch is complete, then one Adversary is dispatched on the integration branch (not three per-ticket advisors).
- R5: given an Adversary finding and a `code-review` finding, when resolved, then the fixes land in one fresh implementer subagent (spec skill) or one commit on top (single-piece skill).
- R6: given the owner says "solo", when the skill runs, then no advisor subagent is dispatched and the handoff says "solo by owner request".

## Constraints
- Each skill follows the repo's `CLAUDE.md`: promoted bucket; top-level `README.md` entry linking the `SKILL.md`, in the User-invoked group; `skills/engineering/README.md` entry with one-line description; entry in `.claude-plugin/plugin.json` `skills`; docs page per skill following `.agents/writing-docs.md` (What it does, When to reach for it, Common questions, It's working if); `ask-chimp` re-read and updated so the router maps both, including how each relates to its base skill; a changeset (minor) like the `triage-with-advisors` one.
- `claude plugin validate . --strict` passes after the manifest change.
- No em-dashes anywhere in new or edited prose. pnpm only if any JS tooling is touched (none expected).
- Dependencies on other skills are explicit Skill tool calls to model-invoked skills only (`tdd`, `code-review`); `/setup-chimp-skills` is "tell the user to run".
- Agent-facing text is terse and uses context pointers, matching the sibling skills' style.

## Test boundaries
There is no executable code, so the seam is the repo's own consistency checks. Primary seam: `claude plugin validate . --strict` plus a repo-wide grep for em-dashes in changed files and a check that each new skill appears in the top-level README, bucket README, `plugin.json`, `ask-chimp` and has a docs page. This catches bookkeeping drift; it misses whether the skill prose actually steers an agent well. Secondary, manual: a dry read of each skill against the acceptance examples above. Prior art: commit `0c21bdd` (triage-with-advisors) shows the full file set.

## Decisions and assumptions
- Assumption: advisors review once after the work lands, not before or per ticket. A pre-flight advisor on the ticket graph is plausible but is deferred, to keep the "one pass" shape the siblings share.
- Assumption: `code-review` is kept and the advisors add a counterexample-seeking angle it lacks, rather than replacing it. Overturn if the owner wants advisors to subsume review.
- Owner: add a Designer to both skills, since UI code is likely. Adversary, Test Skeptic and Designer (single); Adversary, Coverage Advisor and Designer (spec).
- Decision: names match the owner's request exactly; `spec-with-advisors` is the structural template for `SKILL.md` and `ADVISORS.md` (shared frame plus per-advisor question).
- Decision: the spec skill restates the `implement-spec` flow rather than referencing it, because user-invoked skills cannot call each other.

## Advisor input
None: no advisors ran (none needed: a skill-authoring change with a sibling precedent).
