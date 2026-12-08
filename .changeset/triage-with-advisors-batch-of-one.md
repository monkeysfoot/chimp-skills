---
"chimp-skills": patch
---

`triage-with-advisors` no longer skips its advisors on a single issue. The advisor table is now binding: every advisor whose trigger fires on any item runs, whatever the batch size, and the report names the unfired trigger for each advisor that didn't run.
