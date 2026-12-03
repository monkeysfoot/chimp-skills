# Credits

`triage-with-advisors` is new in the chimp-skills fork, the companion of `spec-with-advisors`. It adapts Matt Pocock's `triage` skill from [mattpocock/skills](https://github.com/mattpocock/skills) (MIT), at revision [`1f8d61c`](https://github.com/mattpocock/skills/commit/1f8d61cb8488f474a657391d7d7bdb78a36642d7) (2026-12-03):

- The triage roles, state transitions, redundancy and prior-rejection checks, claim verification, AI disclaimer, needs-info template, and the PR-as-issue framing come from `triage`'s `SKILL.md`.
- [AGENT-BRIEF.md](./AGENT-BRIEF.md) and [OUT-OF-SCOPE.md](./OUT-OF-SCOPE.md) are verbatim copies of the files of the same name in upstream `triage`. They are copied rather than linked because `triage` is user-invoked and cannot be reached from another skill, and a cross-folder link would break a standalone install.

The lead-decides-then-one-approval flow, the advisor roster, and the owner-reserved decisions are this fork's own.
