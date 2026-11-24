---
name: qa
description: Check a rendered video against its storyboard and STYLE.md targets with measurements (black or frozen frames, still stretches, loudness, loop seam, text timing and safe zones) and then a first-time viewer review. Use after every render and before calling a video done.
argument-hint: <rendered video>
---

# Video QA

The dna rule applies: not watched means not done. Never call a video finished from its code.

## 1. Measure

```bash
python <pack>/tools/probe.py out.mp4 out_qa
ffmpeg -i out.mp4 -vf "blackdetect=d=0.2:pix_th=0.1" -an -f null - 2>&1 | grep black_start
ffmpeg -i out.mp4 -vf "freezedetect=n=0.003:d=1" -an -f null - 2>&1 | grep freeze_start
```

Compare against **Targets for QA** in `STYLE.md` and write a pass or fail per target in
`QA.md`: still stretches, loudness (−14 ± 1 LUFS for social platforms), loop seam, duration, no
black or frozen frames that the storyboard did not ask for.

## 2. Look

Put frame 0 and the last frame side by side when the video loops. Read the contact sheet and,
for every card in the storyboard, a full-size frame from the middle
of its time:

- The text is readable, inside the safe zone (9:16: keep it out of the top ~12% and bottom ~20%,
  where the platform's interface sits), and never covers the thing it describes.
- The visual at that moment shows what the card says.
- Characters stay on model from beat to beat.

## 3. Sound

You cannot hear it: say so. Measure instead: `python <pack>/tools/sound_probe.py out.mp4 out_sound --tags`
gives tempo, grid share, classes, notes, card sync against chance and the AudioSet profile;
compare each with the reference numbers in `STYLE.md`. Also check loudness and clipping.
Captions that fade out before the beat read as late: swap them on the beat.
When a sync check fails, read the spectrogram at that moment before touching anything: a missing onset
can be a mix problem (a soft hit under noise) rather than a timing problem. Any change to a probe is re-validated
on synthetic clicks and on the reference before its numbers are trusted.

## 4. First-time viewer

Spawn the `viewer` agent with the contact sheet, the storyboard and `STYLE.md` only. Fix what it
flags as a swipe point before polishing anything else, then render and run this skill again.
A contact sheet samples at 2 fps: check any timing claim against the probe or a frame extracted
at the exact time before acting on it.
