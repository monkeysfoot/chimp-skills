---
"chimp-skills": minor
---

`improve-codebase-architecture` now runs one cooperative pass of read-only advisors (Skeptic, and a Precedent Advisor when candidates touch ADRs or glossary terms) on its drafted candidates before rendering the HTML report. Adopted findings reshape badges and the Top recommendation, and the report gains an Advisor notes section. Say "no advisors" or pass `--no-advisors` to skip the pass.
