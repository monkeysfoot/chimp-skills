---
"chimp-skills": patch
---

`spec-with-advisors` and `to-spec-with-advisors` no longer skip advisors because a draft looks simple. The advisor table is now binding: every advisor whose trigger fires runs, and the handoff names the unfired trigger for each advisor that didn't.
