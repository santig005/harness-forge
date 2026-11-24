---
name: pitch
description: Build and rehearse a hackathon pitch from the event's rubric - timed structure, a person-first opening, a demo script with a recorded backup, why the sponsor technology is essential, likely judge questions - then score a rehearsal with the judge agent. Use once the core flow works, and again before the final presentation.
argument-hint: [pitch length]
---

# Pitch

Needs `EVENT.md` (rubric, pitch length, required content) and the decision in `DECISIONS.md`.
Writes `PITCH.md` in the project.

## 1. Headline check first

Compare the one-sentence description against `RECON.md`. If it sits in a crowded theme, rewrite
it to lead with the differentiator. In Medellín our repo headlined "credit history from sales",
the most crowded corner of the event, while its real differentiators (NFC collection, income and
bills in one statement) were buried.

## 2. Structure, timed to the slot

| Share of time | Section |
|---|---|
| ~15% | One person and the moment it hurts, one striking number |
| ~10% | What we built, in one sentence; why it beats today's workaround |
| ~40% | Live demo of the core flow, exact clicks |
| ~15% | Why the sponsor technology is essential, one simple diagram |
| ~20% | Impact with a number, what comes after the event, one learning about the technology |

Cover every item the organizers require. Skip team and stack slides unless required; judges
have said they do not want them. One name, one logo, one visual identity.

## 3. Demo script and backup

- Exact clicks and words, same accounts and amounts every time.
- Show where the flow is bent or limited, and let the technology itself refuse something on
  stage when that proves the point (an over-limit payment the wallet rejects).
- Record the demo video before the final deadline and keep it open, ready to play. If the live
  demo fails, do not debug on stage: play the recording.

## 4. Questions

List the ten most likely questions from the rubric and the domain ("why not the local
alternative?", "who pays?", "what happens when it fails halfway?", "is this regulated?"), each
with a two-sentence answer.

## 5. Rehearse

Spawn the `judge` agent with `EVENT.md` and `PITCH.md` (and the repo if mentors review code).
Fix its top three changes. Then a real run-through with a timer, under the limit, at least twice,
on the laptop and browser used on stage.
