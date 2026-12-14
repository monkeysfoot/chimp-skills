---
"chimp-skills": minor
---

Add **`tickets`**, a model-invoked skill that lists the tracker's issues as a table: number, title, a tick when closed, and status (triage state, then labels), with a two-line description under each row. Plain `/tickets` shows open issues; anything typed after it is the filter (`closed`, `bug`, `mine`, `#12`, free search). It only reads the tracker, and in a fork it checks that `gh` points at the user's own repo, not the parent.
