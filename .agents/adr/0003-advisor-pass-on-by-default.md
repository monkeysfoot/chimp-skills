# Advisor pass on by default, not a `-with-advisors` twin

`implement`, `implement-spec`, `triage`, `to-spec` and `prototype` each had a `-with-advisors` twin that added one cooperative, read-only **Advisor pass** before hand-back. We folded each twin into its base skill, renamed `spec-with-advisors` to `spec`, and made the pass the default. The user turns it off with plain words ("no advisors", "skip advisors") or the `--no-advisors` argument. The pass runs whoever invokes the skill, so a model-invoked `prototype` also spends its advisors.

Later skills gained the pass directly, with no twin to fold: `wayfinder` (at initial charting only).

We chose quality by default over token and time cost. Paired skills doubled the surface to maintain and route in `ask-chimp`, and each change had to land twice. A per-repo config default was also rejected: one rule, overridable in the request, is easier to reason about. Removing the old names was a breaking (major) release.

Later skills gained the same default pass, with the same off switch: `to-tickets` (#11).
