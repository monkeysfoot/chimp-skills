---
"chimp-skills": minor
---

`wayfinder` now runs one cooperative, read-only advisor pass when it charts a new map. The destination, draft tickets (labelled D1, D2...), ordering edges and fog go to a drafts file outside the repo; an Adversary (always) and a Scope Advisor (when there are Out of scope or Not yet specified entries) review it concurrently before anything is filed. Sessions that resume an existing map run no pass. Say "no advisors" or pass `--no-advisors` to skip it.
