---
"chimp-skills": minor
---

`prototype` now offers to post the prototype when it hands it over, if a skill that posts prototypes is available. It asks once, and that skill handles the rest. The UI variant switcher is now hidden by default and shown by an explicit flag (`PROTOTYPE=1`, or the framework's prefixed form such as `VITE_PROTOTYPE=1`) that the prototype's run command sets. It used to show in any non-production build.
