---
"chimp-skills": minor
---

`triage` has two modes again. Naming exactly one item ("let's look at #42") runs **Walk**: it recommends a category and state and waits for your direction, grills an under-specified item (and may edit `GLOSSARY.md` and ADRs, left uncommitted for you), runs one advisor pass on the final draft, then stops for approval. It resumes from prior triage notes with an updated picture. Several items, a filter or "what needs attention" runs **Batch**, the existing flow. "Walk me through these" and "batch #42" override the choice. The old three-bucket "what needs attention" listing is gone; browse with `/tickets`.
