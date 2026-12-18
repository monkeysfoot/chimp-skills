# Advisor briefs

Send each chosen advisor this shared frame plus its own question. Fill the angle brackets. Keep the message short: point at files rather than pasting them.

## Shared frame

```
You are the <Advisor> on a spec review. You are advising, not deciding: the lead owns the spec.

Spec draft (read it, do not edit it): <absolute path to SPEC.md>
Project root: <path>
<Port only: Reference: <where to read it> at <pinned version>. Target: <target>.>

Your question: <the advisor's question, below>

Rules:
- Read-only. Do not edit, create or delete any file, run installs, or touch git.
- Report at most three findings, the ones that would most change what gets built. Fewer is fine. "No findings" is a valid, useful answer.
- Each finding is concrete: a real input, sequence, screen step or reference behaviour, not a general worry.
- Do not restate requirements that are already fine, and do not propose new scope beyond your question.

Reply in exactly this shape:

1. Requirement: <R-number or section it affects, or "missing">
   Evidence: <the counterexample, journey step, or reference behaviour, with file:line or URL where you have one>
   Edit: <the replacement or added spec text you propose>
```

## Questions

**Adversary.** Find the counterexample. Which input, sequence of actions, concurrent use, or prior state makes a requirement contradict another, leaves the outcome undefined, or passes every acceptance example while still being wrong? Prefer findings that come with the missing acceptance example.

**Designer.** Walk the actual UI journey, step by step, as a first-time user and as a returning one. Where does the user stall, lose work, see an empty or error state the spec never defines, or need feedback the spec does not promise? Judge the journey, not visual style.

**Port Advisor.** Compare against the pinned reference. Where will the target observably differ (output, errors, defaults, ordering, formats, edge-case handling) in a way the spec neither requires as parity nor declares as a deliberate difference? Cite the reference behaviour you checked.
