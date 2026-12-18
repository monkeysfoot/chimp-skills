# `diagnosing-bugs` gates its advisor pass on a trigger

ADR 0003 makes the advisor pass unconditional in each advisor skill. `diagnosing-bugs` is the exception: its single Adversary runs at Phase 5 only when the fix changes a symbol with callers outside the bug's path, or a Phase 3 hypothesis went unfalsified by the loop. Otherwise it skips the pass and cites the evidence for each untriggered condition (the caller search and its count, the loop result that falsified each hypothesis). "no advisors" and `--no-advisors` still turn it off.

The skill is model-invoked and fires often, sometimes on bugs that are small, so an always-on pass would spend a subagent on most runs for little gain. Phases 1 to 4 already have the feedback loop as their independent check; only the fix, its regression test and the root-cause claim lack one, and they are riskiest exactly when the trigger fires. Requiring the skip to cite evidence keeps the gate from becoming a quiet way to never run the pass.
