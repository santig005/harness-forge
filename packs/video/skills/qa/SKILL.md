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
ffmpeg -nostats -i out.mp4 -af ebur128=peak=true -f null - 2>&1 | tail -12          # stereo
ffmpeg -nostats -i out.mp4 -ac 1 -af ebur128=peak=true -f null - 2>&1 | tail -12    # mono
```

Compare against **Targets for QA** in `STYLE.md` and write a pass or fail per target in
`QA.md`: still stretches, cadence (ones, twos or threes, as in the reference), loudness
(−14 ± 1 LUFS for social platforms), true peak at or below −1.5 dBTP in stereo and in mono (AAC
and phone speakers clip above it), loop seam, duration, no black or frozen frames that the
storyboard did not ask for. Loudness more than 1 LU low with a voice: report the voice stem's crest
factor; a dynamic voice (~22 dB) stops a peak-limited normalisation short, so compress the voice
first (about −22 dB threshold, 3:1), then gain and limit. Every pop the probe lists is a planned cut, flash or element meant to
snap in; an unplanned one is a glitch or a camera key a few frames long.

## 2. Look

Put frame 0 and the last frame side by side when the video loops. Read the contact sheet and,
for every card in the storyboard, a full-size frame from the middle
of its time:

- The text is readable, inside the safe zone (9:16: keep it out of the top ~12% and bottom ~20%,
  where the platform's interface sits), and never covers the thing it describes.
- The visual at that moment shows what the card says.
- Characters stay on model from beat to beat.
- When `STYLE.md` states the look as limits, one frame read at 1:1 meets them (pixel size, palette,
  dither), and the episode still matches the approved style frame.

Stills rendered at a smaller scale predict the final only if every pixel-sized value (outline
width, blur radius, grain) scales with the output height; check one still at final scale.

## 3. Sound

You cannot hear it: say so. Measure the muxed MP4, never the stand-alone mix: encoding and muxing
can shift sound against picture. Check that the mix is the MP4's first audio track: Remotion writes a
silent one, so mux with `-map 0:v:0 -map 1:a:0`. Run `python <pack>/tools/sound_probe.py out.mp4 out_sound --tags`. It
gives tempo, grid share, classes, notes, card sync against chance and the AudioSet profile;
compare each with the reference numbers in `STYLE.md`. Also check loudness and clipping.
Captions that fade out before the beat read as late: swap them on the beat.
When a sync check fails, read the spectrogram at that moment before touching anything: a missing onset
can be a mix problem (a soft hit under noise) rather than a timing problem. Any change to a probe is re-validated
on synthetic clicks and on the reference before its numbers are trusted.

With a voice, the words can be measured: `whisper out.mp4 --word_timestamps True --output_format json`,
diff the transcript against the script, and name every card that appears before its word is spoken
or after it ends. A cue anchored to a word the transcript does not contain fails.

Close the section with the five riskiest timestamps (largest sync error, long sounds such as risers,
the reveal, the loop seam) for a person to check with headphones, and leave them in `QA.md`.

## 4. First-time viewer

Spawn the `viewer` agent with the contact sheet, the storyboard and `STYLE.md` only. When there
is a reference, add side-by-side sheets: our frame next to the reference frame at the same beat.
The viewer scores each style area out of 10 and names fixes by frame. Fix what it flags as a swipe
point before polishing anything else, then render and run this skill again; keep the scores per
round in `QA.md`.
A contact sheet samples at 2 fps: check any timing claim against the probe or a frame extracted
at the exact time before acting on it.

## 5. Before delivering

- Two renders of the same frame are identical: no unseeded random, no wall-clock time. Anything
  with a history (a lagging camera, a simulation) is computed once from t = 0 and read back, never
  carried from the previous frame, so frames render correctly in any order.
- Fonts are embedded and loaded: a silent fallback changes the look without any error.
- Every music track and sound effect is listed in `CREDITS.txt` with its source and licence, and
  the licence page was checked today for this platform and use. An unknown licence blocks publishing.
- With a music bed, also deliver a version without the music and with the effects kept, so the
  video can be posted with platform audio.
- Optionally check the export against the platform's limits (codec, size, length), for example
  with ffmpeg-skill's `check.py --platform`.
