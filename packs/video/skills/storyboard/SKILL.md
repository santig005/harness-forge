---
name: storyboard
description: Write a video's beat sheet before building it - hook in the first two seconds, one idea per on-screen card, a visual change at least every two seconds, sourced facts, sound cues tied to visual events, and a loop back to the first frame - checked against BRIEF.md and STYLE.md. Use before building any video, and when a draft feels slow.
argument-hint: <topic>
---

# Storyboard

Reads `BRIEF.md` and, if present, `STYLE.md`. Writes `STORYBOARD.md` and, for code engines, a
machine-readable beat list the composition and the audio read (cue names and seconds), so
visuals and sound share one clock. With a voice, that clock comes from the recorded track's word
timestamps (`whisper --word_timestamps True`), not from the script: cards start on their words,
and a visual reaction (expression, action) lands 0–3 frames before its word. Write voiced cues as
`at: <word>` (or `<word>#n` for its n-th occurrence) and resolve them to seconds from the transcript at
build time, so a new take of the voice does not break them.

## Rules

1. **Hook in two seconds:** a question or a claim about the viewer ("your", "you") with a
   visual already moving. No logo, no title card.
2. **One idea per card:** at most four or five words on screen, the key word highlighted, each
   card held long enough to read (about 0.35 s per word, minimum 1.2 s).
3. **Something changes at least every two seconds:** camera, a reveal, a prop reacting, a card.
   The QA probe flags still stretches over 1.5 s.
4. **Show the mechanism, not a picture of the topic:** an x-ray, a cut-away, objects lighting up
   as causes. Abstract ideas get a physical stand-in.
5. **Facts carry sources** in the storyboard (not on screen): link and what exactly it supports.
   Round numbers honestly and keep the claim within what the source says.
6. **Sound follows events:** every reveal, card and prop reaction has a cue; silence is a cue too
   (a held breath before the turn).
7. **End on the first frame** when the platform rewards loops, with the call to action just before.
   Every animated value (pose, light, sky, props) returns to its opening value, not only the camera.
   A sound that rings past the last frame is mixed back onto the start, so the seam does not click.
8. **Make every change visible:** a replacement, count or transformation gets a marker the viewer
   can see (before/after color, a flash, a counter). Moving debris never crosses the subject toward
   the camera; a flying plank once read as an oar and the whole idea was lost.
9. **In styles cut to a musical grid**, swap cards hard on the bar line and let props react on
   the beat (a squash per beat loops cleanly when the length is a whole number of beats).
   No card holds longer than the rest; split a long final line into two cards. At most three
   whole-frame hits (shake, flash, camera punch) per video; on other beats only elements react.
10. **Cut mid-motion:** both sides of a cut move along the same axis and direction, ideally with one
    object carrying the eye across. A scene that has finished entering gets more story, not idle
    breathing. Leave 0.3–0.75 s of stillness between an action and its result: the action stops,
    the camera keeps a slow push-in, since a pixel-still span reads as a freeze.
11. **In a series, differ from the last two episodes:** compare the new one with them on the series
    kit's variable list (opening image, set, signature move, ending) and change at least half. The
    fixed list (character, look, captions, end card) stays.

## Format

```markdown
| t (s) | Camera / visual | On-screen text (highlight) | Sound | Source |
|---|---|---|---|---|
| 0.0–2.4 | Macro on … | ¿ERES EL **MISMO**…? | soft pluck + room tone | — |
```

Then the list of cue names with times, and the facts with their sources. Before building, read
it once as a first-time viewer: where would you swipe? Fix that beat first.
