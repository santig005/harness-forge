---
name: kickoff
description: Start a video project, series or channel - interview for format, length, look, characters, topic type, production engine, sound and budget, check the theme's saturation, and write a series brief plus a thin agent file into a new or existing repo. Use when someone wants to start making videos, a new series, or a new format in an existing video repo.
argument-hint: <target folder> [idea or reference link]
---

# Video kickoff

Goal: a series brief that every later step (reference, storyboard, build, QA) reads, so each
video is judged against the same decisions instead of taste of the day.

## 0. New repo or existing one

- **New folder:** the project is born here; you will write `AGENTS.md` and `CLAUDE.md`.
- **Existing repo (it already has `AGENTS.md`, `CLAUDE.md` or a pipeline):** read them first and
  reuse its engine, tools and conventions. Never overwrite them: put the series under its own
  folder (`series/<name>/` or the repo's equivalent) and add one pointer line to the repo's agent
  file. Do not touch uncommitted work you did not create.

## 1. Interview (one batch, skip what is already known)

| Question | Why it matters |
|---|---|
| Platform and aspect (Reels/TikTok/Shorts 9:16, YouTube 16:9) | Safe zones, length, loop |
| Length and pace (15–60 s short, 3–15 min long) | Beats per video, card timing |
| Look: 2D, 3D, mixed; one set or many | What the engine must build. Undecided: render one beat in 3–4 looks with the same timing and choose from the frames |
| Characters: fixed cast, narrator, or none | Character bible and consistency checks |
| Topic type: evergreen, news, stories, explainers | News and facts switch on source checks |
| Sound: voice, or music and effects only | Timing source (voice timeline vs beat sheet) |
| Engine: code (Remotion, three.js), AI generation, or hybrid | Tools, cost, reproducibility |
| Budget: free and local only, or paid credits | Rules out paid generators or allows them |
| Language of on-screen text | Copy and fonts |
| A reference video, if any | Run `/video:reference` next |

## 2. Is the theme worth it

Run `/dna:discover` on the theme with video sources: search the platform for the same topic and
format, count channels and recent videos, note views relative to followers, and name the
gap this series fills. Kill or adjust criteria are written before searching.

## 3. Write

- `BRIEF.md` (series folder): the answers above, the audience in one sentence, the promise of
  the series in one sentence, what a video in this series never does, and the discovery verdict.
- Facts policy: every on-screen fact carries a source in the storyboard; for news, the date the
  fact was checked.
- Characters: original only. A reference's style can be learned; its characters, logo, voice and
  footage are never copied.
- Sound policy: where music and effects come from (CC0, a licence that allows this platform, or
  made for the series) and that each one's source and licence goes into `CREDITS.txt`. Search in
  this order: a catalogue whose API returns the licence with each file, then a generator, never
  ripped audio. A change of voice engine means checking the loudness chain again: a more natural
  voice is more dynamic and mixes quieter through the same chain.
- In a new repo: `AGENTS.md` (engine commands once they exist, hard rules: originality, facts with
  sources, not verified means not done) and `CLAUDE.md` with `@AGENTS.md`.
- `.harness/manifest.json` with the pack version and the answers.

Next: `/video:reference` if there is a reference, otherwise `/video:storyboard`.
