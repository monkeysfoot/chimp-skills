---
"chimp-skills": minor
---

`diagnosing-bugs` gains a conditional advisor pass at Phase 5. When the fix changes a symbol with callers outside the bug's path, or a Phase 3 hypothesis went unfalsified, a read-only Adversary checks in a disposable copy that the regression test (or the Phase 1 loop) goes red with the fix reverted, that the root cause explains every symptom, and that no other caller breaks. Otherwise the hand-back cites the evidence for skipping. Say "no advisors" or pass `--no-advisors` to skip it.
