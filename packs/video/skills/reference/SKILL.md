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
hard cuts, average shot length, motion per second, still stretches over 1.5 s, the loop seam,
loudness, a 2-fps contact sheet and a waveform.

## 2. Look at it

Read `sheet.jpg` (left to right, two frames per second) and `wave.png`. If a moment matters,
extract it at full size: `ffmpeg -ss <t> -i ref.mp4 -frames:v 1 f.jpg`.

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
| Sound | Voice or not; music character and tempo; effects tied to visual events; loudness target |
| Loop | Whether the end returns to the first frame, and the seam value |
| What makes it work | Three sentences: why a viewer does not swipe |

Close with **Targets for QA**: the numbers our render must meet (for example "no still stretch
over 1.5 s, a text change every 2–3 s, loudness −14 ± 1 LUFS, loop seam under 0.03").
