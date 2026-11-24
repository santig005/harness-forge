---
name: ideate
description: Generate and choose a hackathon idea through the judges' eyes - research past winners, judges' stated preferences and how crowded each theme is, write candidate canvases, score them with the event rubric via the judge agent, and record the decision. Use after kickoff, or before the event when research (not code) is allowed.
argument-hint: [time budget]
---

# Ideate

Needs `EVENT.md` (from `/hackathon:kickoff`). Research is usually allowed before the event even
when code is not; check the pre-built policy in `EVENT.md`.

Time budget: in a sprint, 90 minutes from start to decision, recon included. Past that, the
decision is made with what exists.

## 1. Recon (with `/dna:discover`)

Hackathon sources, in order of value:

1. **Past winners** of this event or series: who won, with what, and the judges' own words
   (talks, podcasts, recaps). Write what they reward and what they never reward.
2. **Saturation:** repos created during past editions' windows that mention the sponsor
   technology, tagged by theme, reported as shares. Name the most crowded and the least crowded
   themes with a record of winning.
3. **Rivals' public repos** for this edition: read, never copy.
4. **The local context:** the problem in this city or country, with a number.

Write it to `RECON.md`, every claim with a link or a count.

## 2. Candidates

Three to six candidates, each as a canvas in `IDEAS.md`:

```markdown
### <name>
- How might we…? <the problem as a question>
- User: <one specific person and the moment it hurts>
- Today they…: <current workaround and why it is bad>
- Solution: <one sentence>
- Why the sponsor technology is essential: <what a plain alternative could not do>
- Crowding: <theme and its share from RECON.md>
- Evidence: <link, number or a conversation with a real person>
- Core flow to demo: <the one end-to-end flow judges must see working>
```

## 3. Score through the judges' eyes

Spawn the `judge` agent with `EVENT.md`, `RECON.md` and `IDEAS.md`. Then apply `/dna:decide`:
the criteria are the event's rubric, **feasibility in the real coding time is a veto**, teammates
score alone before comparing. A crowded theme can still win, but the decision must state the
twist that escapes the crowd, and the pitch must lead with that twist.

## 4. Hand off

Record the decision in `DECISIONS.md`, set the target prize, then run `/dna:scope` to fill the
Must/Won't list and the checkpoints in `PLAN.md`.
