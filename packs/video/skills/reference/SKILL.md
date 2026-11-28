---
name: reference
description: Turn a reference video (a link or a file) into a measurable STYLE.md - shot length, cuts, camera, motion, on-screen text, palette, structure, sound and loop - so a new video can be built and checked against numbers instead of "make it look like this". Use when someone shares a video they want to emulate.
argument-hint: <video URL or file>
---

# Reference

Learn the style, never copy the content: characters, logos, voice and footage stay theirs.

## 1. Get it and measure it

```bash
yt-dlp -o "ref.%(ext)s" "<url>"            # public posts; otherwise ask for the file
python <pack>/tools/probe.py ref.mp4 ref_probe
```

`<pack>` is this plugin's folder (two levels above this skill). The probe gives duration, fps,
hard cuts, average shot length, motion per second, still stretches over 1.5 s, drawings per second
(cadence), pops, the loop seam, loudness, a 2-fps contact sheet and a waveform. For a series,
measure several videos of the reference channel and write the median and range, not one video's
numbers. Mask burned-in captions before measuring colour or lines: their outlines read as ink.

Then the sound, which is half the style:

```bash
python <pack>/tools/sound_probe.py ref.mp4 ref_sound --tags   # --tags downloads an AudioSet model once
ffmpeg -i ref.mp4 -lavfi "showspectrumpic=s=1800x600:legend=1:fscale=log:scale=log" spec.png
```

It gives tempo, how tightly events sit on the 16th grid, each onset's class (kick/bass,
bell/mallet, low pluck, hat/noise), notes and key, silences, what an AudioSet model hears per
second, and how sound lines up with caption changes and motion spikes, against the chance level.

When the reference has a voice, its syllables land in the onsets and blur tempo and grid. Split it
first and probe the music stem as well as the mix:

```bash
ffmpeg -i ref.mp4 -vn ref.wav && demucs --two-stems=vocals ref.wav   # → separated/htdemucs/ref/no_vocals.wav
python <pack>/tools/sound_probe.py separated/htdemucs/ref/no_vocals.wav ref_music
```

## 2. Look at it, at full size

Read `sheet.jpg` (left to right, two frames per second), `wave.png`, `spec.png` and the sound
timeline. **Then extract at least three frames at full resolution and read 1:1 crops of a face,
a gradient and a text block** (`ffmpeg -ss <t> -i ref.mp4 -frames:v 1 f.jpg`, then crop ~600 px).
The rendering technique (pixel art, dithering, outlines, grain, cel shading) is invisible in a
contact sheet, and so is the cadence: hand-made looks hold each drawing two or three frames, which the
probe's drawings per second shows. A style named "stop-motion clay" was measured as smooth 3D animated on
twos: the cadence carried most of the look. We once described a dithered pixel-art render as "soft clay 3D" from 216 px
thumbnails and built the wrong look.

Check whether the edit follows the music: divide the gaps between caption changes and the hard
cut times by the beat length. Whole numbers (one card per bar, a cut on a downbeat) mean the
picture is cut to a grid, and the new video should be built on the same grid.

## 3. Write `STYLE.md`

Every line is something the QA step can check. Fill each section with what you saw and the
number that describes it:

| Section | What to write |
|---|---|
| Format | Aspect, duration, fps |
| Structure | Beats with times: hook, mechanism, causes or turns, payoff, call to action, loop |
| Camera | Hard cuts (count, when); continuous moves (macro, push, pull-out, orbit) and their pace |
| Motion | Probe minimum and mean motion per second; longest still stretch (target: none over 1.5 s) |
| On-screen text | Words per card, seconds per card, position, font character, highlight color and rule |
| Visual language | Set, palette (hex), lighting, materials, how the abstract is shown (x-ray, overlays, props lighting up) |
| Rendering | Technique seen at 1:1: pixel size, dithering, palette, outlines, shading style; cadence (drawings per second: on ones, twos or threes). When the look allows, write it as limits QA can check: internal resolution and filter, polygon or texel budget, palette size, dither. Limits apply to geometry; a face stays a clean texture drawn flat |
| Sound | Voice or not; tempo and grid; key and notes; instrument classes and their shares; AudioSet tags; arrangement by bar; silences; loudness |
| Sync | Share of caption changes and motion spikes with a sound within 50 ms, against chance; cards per bar |
| Loop | Whether the end returns to the first frame, and the seam value |
| What makes it work | Three sentences: why a viewer does not swipe |

Close with **Targets for QA**: the numbers our render must meet (for example "no still stretch
over 1.5 s, a text change every 2–3 s, loudness −14 ± 1 LUFS, loop seam under 0.03", and for
sound: tempo, grid share, the main notes, class shares, card-sync share, the AudioSet profile).
Re-run both probes on our render and fill a side-by-side table: that table is the style distance.

Once a look is approved, add a **Decisions** table (section, reference, ours, why) for every place we
chose to differ, and save the approved frame next to `STYLE.md` (`style-frame.png`). Later episodes
are checked against both, not against a memory of the reference.
