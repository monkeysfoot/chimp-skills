---
"chimp-skills": major
---

The advisor pass is now the default: the `-with-advisors` skills are folded into their base skills and removed.

| Old | Now |
| --- | --- |
| `implement-with-advisors` | `implement` |
| `implement-spec-with-advisors` | `implement-spec` |
| `triage-with-advisors` | `triage` |
| `to-spec-with-advisors` | `to-spec` |
| `prototype-with-advisors` | `prototype` |
| `spec-with-advisors` | `spec` |

Each skill runs one cooperative pass of read-only advisors before it hands back. To skip it for a run, say "no advisors", "skip advisors" or "solo", or pass `--no-advisors`. `prototype` stays model-invoked and runs its advisors when the agent reaches for it too. `triage` is now batch-first with one approval (the old one-item-at-a-time walk is gone; "move #42 to ready-for-agent" still applies a role directly), and `prototype` asks its offer to post last, after the advisor notes.
